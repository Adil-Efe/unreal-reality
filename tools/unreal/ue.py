"""Açık Unreal'de ya da ayrı bir komut satırı sürecinde Python betiği çalıştırır.

Kullanım:
  python ue.py --proje "<proje klasörü ya da .uproject>" betik.py [ad=değer ...]
  python ue.py --proje "<...>" --ayri betik.py [ad=değer ...]

ad=değer çiftleri betiğin içinde ARG sözlüğü olur (değer JSON ise çözülür).
--ayri: pencere açmadan ikinci bir süreç başlatır. Toplu varlık okuma ve kurma işi
burada yapılır; süreç çökerse açık Unreal etkilenmez.

Gerekenler: projede Python eklentisi; açık Unreal için ayrıca uzaktan çalıştırma
(bRemoteExecution=True, yalnızca 127.0.0.1). Birden çok Unreal açıksa proje adıyla ayrılır.

Çökme bekçisi: hata kataloğundaki C01, C02 ve C04 tetikleyicilerini içeren betik
gönderilmez.

Çıkış kodu: 0 = tamam, 1 = betik hata verdi, 2 = çalışamadı, 3 = Unreal kapandı.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
INSIDE = Path(__file__).resolve().parent / "inside"
SAFE_OUTPUTS = {"EMISSIVE_COLOR", "OPACITY", "OPACITY_MASK", "BASE_COLOR", "METALLIC", "SPECULAR", "ROUGHNESS",
                "NORMAL", "SUBSURFACE_COLOR", "AMBIENT_OCCLUSION", "WORLD_POSITION_OFFSET", "REFRACTION",
                "MATERIAL_ATTRIBUTES", "FRONT_MATERIAL"}
PRIVATE = re.compile(r"loginid|epicaccount|auth", re.I)  # günlükteki oturum bilgisi hiçbir yere yazılmaz


class UnrealError(Exception):
    def __init__(self, code, text):
        super().__init__(text)
        self.code = code


def project_file(project):
    p = Path(project)
    if p.suffix == ".uproject" and p.is_file():
        return p.resolve()
    found = sorted(p.glob("*.uproject")) if p.is_dir() else []
    if len(found) != 1:
        raise UnrealError(2, f"{p.as_posix()} içinde tek bir .uproject bulunamadı")
    return found[0].resolve()


def engine_folder(uproject):
    """Motor: UE_MOTOR ortam değişkeni, sonra kayıt defteri, sonra Epic başlatıcısının listesi."""
    if os.environ.get("UE_MOTOR"):
        return Path(os.environ["UE_MOTOR"])
    version = json.loads(uproject.read_text(encoding="utf-8-sig")).get("EngineAssociation", "")
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, rf"SOFTWARE\EpicGames\Unreal Engine\{version}") as key:
            return Path(winreg.QueryValueEx(key, "InstalledDirectory")[0])
    except (ImportError, OSError):
        pass
    try:
        listing = Path(os.environ.get("PROGRAMDATA", "C:/ProgramData")) / "Epic/UnrealEngineLauncher/LauncherInstalled.dat"
        for item in json.loads(listing.read_text(encoding="utf-8-sig"))["InstallationList"]:
            if item["AppName"] == f"UE_{version}":
                return Path(item["InstallLocation"])
    except (OSError, KeyError, ValueError):
        pass
    raise UnrealError(2, f"Unreal {version} klasörü bulunamadı; UE_MOTOR ortam değişkenine yolunu yaz")


def check(code):
    """Bilinen çökme tetikleyicisi varsa nedenini döndürür."""
    for size in re.findall(r"StreamingPoolSize\D{0,4}(\d+)", code):
        if int(size) >= 2048:
            return "C01: Nanite havuzu 2048 MB'ın altında olmalı"
    if "import_asset_tasks" in code and "# C02: guvenli" not in code:
        return "C02: model ve doku almak için import_assets.py kullanılır"
    for args in re.findall(r"get_material_property_input_node(?:_output_name)?\(([^\n]*)", code):
        if "# C04: guvenli" in args:
            continue
        name = re.search(r"MP_([A-Z_]+)", args)
        if not name or name[1] not in SAFE_OUTPUTS:
            return "C04: malzeme çıkışı yalnızca adı yazılı, bilinen bir çıkışla sorulur"
    return None


def prepare(scripts, arg):
    code = "\n".join(Path(s).read_text(encoding="utf-8") for s in scripts)
    reason = check(code)
    if reason:
        raise UnrealError(2, f"gönderilmedi, {reason}")
    code = f"import json\nARG = json.loads({json.dumps(arg)!r})\nprint('UR_BASLADI')\n{code}\nprint('UR_BITTI')\n"
    handle, name = tempfile.mkstemp(prefix="ur_", suffix=".py")  # metin yerine dosya: içinde ".py " geçen metni Unreal dosya adı sanıyor
    with os.fdopen(handle, "w", encoding="utf-8") as f:
        f.write(code)
    return Path(name).as_posix()


def crash_note(uproject, since):
    folders = [p for p in (uproject.parent / "Saved/Crashes").glob("*") if p.stat().st_mtime > since]
    if not folders:  # rapor gönderimi kapalıyken klasör oluşmaz, neden günlükte kalır
        return crash_from_log(uproject.parent / f"Saved/Logs/{uproject.stem}.log", since)
    newest = max(folders, key=lambda p: p.stat().st_mtime)
    try:
        text = (newest / "CrashContext.runtime-xml").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return newest.name
    error = re.search(r"<ErrorMessage>([^<]*)", text)
    stack = re.search(r"<CallStack>([^<]*)", text)
    lines = [x for x in (stack[1].split("\n")[:4] if stack else []) if not PRIVATE.search(x)]
    return f"{newest.name}: {error[1] if error else '-'} | {' > '.join(lines)}"


def crash_from_log(log, since):
    try:
        if log.stat().st_mtime < since:
            return "yeni çökme kaydı yok"
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return "günlük okunamadı"
    begin = next((i for i, x in enumerate(lines) if "=== Critical error" in x), None)
    if begin is None:
        return "günlükte çökme satırı yok"
    found = [x.split("Error: ", 1)[-1].strip() for x in lines[begin + 1:begin + 12] if not PRIVATE.search(x)]
    return " | ".join(re.sub(r"\[Callstack\] 0x\w+ ", "", x) for x in found if x)[:600]


def run_open(uproject, script, wait):
    found = list((engine_folder(uproject) / "Engine/Plugins").glob("*/PythonScriptPlugin/Content/Python/remote_execution.py"))
    if not found:
        raise UnrealError(2, "motorda PythonScriptPlugin bulunamadı")
    sys.path.insert(0, str(found[0].parent))
    import remote_execution as remote
    config = remote.RemoteExecutionConfig()
    config.multicast_bind_address, config.multicast_ttl = "127.0.0.1", 0
    session, start = remote.RemoteExecution(config), time.time()
    session.start()
    try:
        node = None
        while not node and time.time() - start < wait:
            node = next((n for n in session.remote_nodes
                         if Path(n.get("project_root", "")).resolve() == uproject.parent), None)
            time.sleep(.3)
        if not node:
            raise UnrealError(2, f"{uproject.stem} açık değil, meşgul ya da uzaktan çalıştırma kapalı")
        try:
            session.open_command_connection(node["node_id"])
            answer = session.run_command(f'"{script}"', unattended=True, exec_mode=remote.MODE_EXEC_FILE)
        except (ConnectionError, RuntimeError, OSError) as e:
            time.sleep(4)
            raise UnrealError(3, f"bağlantı koptu ({type(e).__name__}); {crash_note(uproject, start)}")
        text = "\n".join(line["output"].rstrip() for line in answer.get("output", []))
        if not answer["success"]:
            raise UnrealError(1, f"{text}\n{answer['result']}")
        return text
    finally:
        session.stop()


# Gözetimsiz çalışmada çökme raporu dışarı gönderilmesin; yalnızca o çalıştırma için geçerlidir.
NO_REPORT = "-ini:EditorSettings:[/Script/UnrealEd.CrashReportsPrivacySettings]:bSendUnattendedBugReports=False"


def run_apart(uproject, script, timeout, gpu):
    program = engine_folder(uproject) / "Engine/Binaries/Win64/UnrealEditor-Cmd.exe"
    log, start = Path(script).with_suffix(".log"), time.time()
    command = [str(program), str(uproject), "-run=pythonscript", f"-script={script}", "-unattended", "-nopause",
               "-nosplash", NO_REPORT, f"-abslog={log}", "-AllowCommandletRendering" if gpu else "-nullrhi"]
    try:
        subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise UnrealError(2, f"ayrı süreç {timeout} saniyede bitmedi, durduruldu")
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines() if log.exists() else []
    log.unlink(missing_ok=True)
    text = "\n".join(x.split("LogPython: ", 1)[1] for x in lines if "LogPython: " in x and not PRIVATE.search(x))
    if "UR_BITTI" not in text:
        crashed = any("=== Critical error" in x for x in lines)
        raise UnrealError(3 if crashed else 1, text + ("\n" + crash_note(uproject, start) if crashed else ""))
    return text.split("UR_BASLADI", 1)[-1]


def run(project, scripts, arg=None, apart=False, wait=15, timeout=580, gpu=False):
    """scripts: tek yol ya da sırayla birleştirilecek yollar. Betiğin yazdıklarını döndürür."""
    uproject = project_file(project)
    script = prepare([scripts] if isinstance(scripts, (str, Path)) else scripts, arg or {})
    try:
        text = run_apart(uproject, script, timeout, gpu) if apart else run_open(uproject, script, wait)
    finally:
        Path(script).unlink(missing_ok=True)
    return text.replace("UR_BASLADI", "").replace("UR_BITTI", "").strip()


def editors(stuck=False):
    """Açık bütün Unreal editörleri: [(süreç numarası, komut satırı)]

    stuck: ekran kartında takılıp ölemeyen süreçler; tek iş parçacığıyla kalır, belleği bırakmaz (C06)."""
    ask = ("Get-CimInstance Win32_Process -Filter \"Name='UnrealEditor.exe'\" | "
           f"Where-Object {{ $_.ThreadCount {'-le' if stuck else '-gt'} 3 }} | "
           "ForEach-Object { '{0}|{1}' -f $_.ProcessId, $_.CommandLine }")
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ask], capture_output=True, text=True, errors="replace").stdout
    rows = (line.partition("|") for line in out.splitlines())
    return [(int(pid), command) for pid, _, command in rows if pid.isdigit()]


def alive(uproject):
    """Bu projenin açık editörünün süreç numarası; yoksa None. Başka projelere bakmaz."""
    for pid, command in editors():
        if uproject.as_posix().lower() in command.replace("\\", "/").lower():  # tam yol: kopya proje aynı adı taşır
            return pid
    return None


def start(project, level, wait=900):
    """Editörü doğrudan çalışma seviyesiyle açar (C03) ve cevap verene kadar bekler.

    -unattended: kurtarma ve çökme penceresi çıkmaz. Çökme raporu dışarı gönderilmez;
    ayar yalnızca bu çalıştırma içindir, projeye yazılmaz."""
    uproject = project_file(project)
    if alive(uproject):
        raise UnrealError(2, f"{uproject.stem} zaten açık")
    program = engine_folder(uproject) / "Engine/Binaries/Win64/UnrealEditor.exe"
    subprocess.Popen([str(program), str(uproject), level, "-unattended", "-nosplash",
                      NO_REPORT],
                     creationflags=0x00000208, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    begin = time.time()
    while time.time() - begin < wait:
        time.sleep(5)
        if not alive(uproject):
            raise UnrealError(3, f"açılırken kapandı; {crash_note(uproject, begin)}")
        try:
            handle, name = tempfile.mkstemp(suffix=".py")
            os.write(handle, b"import unreal\nprint(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)"
                             b".get_editor_world().get_path_name().split('.')[0])\n")
            os.close(handle)
            opened = run_open(uproject, Path(name).as_posix(), 5).strip()
            if opened.endswith(level):
                return round(time.time() - begin)
        except UnrealError as e:
            if e.code == 3:
                raise
        finally:
            Path(name).unlink(missing_ok=True)
    raise UnrealError(2, f"{wait} saniyede {level} açılmadı")


def spilled(pid):
    """Sürecin ekran kartına sığmayıp sistem belleğine taşan grafik belleği, GB; okunamazsa None (C05)."""
    ask = (f"((Get-Counter '\\GPU Process Memory(pid_{pid}_*)\\Shared Usage' -EA SilentlyContinue).CounterSamples | "
           "Measure-Object CookedValue -Sum).Sum")
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ask], capture_output=True, text=True, errors="replace").stdout
    try:
        return round(float(out.strip().replace(",", ".")) / 2 ** 30, 1)
    except ValueError:
        return None


def game_path(text):
    """Git Bash "/Game/..." yolunu "C:/Program Files/Git/Game/..." yapar; geri çevirir."""
    return re.sub(r"^[A-Za-z]:/.*?/Git(?=/(?:Game|Engine)/)", "", text)


def value(text):
    text = game_path(text)
    try:
        return json.loads(text)
    except ValueError:
        return text


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--proje", required=True)
    ap.add_argument("--ayri", action="store_true")
    ap.add_argument("betik")
    ap.add_argument("arg", nargs="*")
    a = ap.parse_args()
    try:
        print(run(a.proje, a.betik, {k: value(v) for k, v in (x.split("=", 1) for x in a.arg)}, a.ayri))
    except UnrealError as e:
        print(f"{'UNREAL KAPANDI' if e.code == 3 else 'ÇALIŞMADI'}: {e}")
        return e.code
    except (OSError, ValueError) as e:
        print(f"ÇALIŞMADI: {e}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
