"""مولّد تلقائياً — مكتبة psutil لـ APL.

مراقبة العمليات والنظام.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية psutil، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PSUTIL_FUNCS = {
    "بيإس_اكسيس_دينيد": "psutil.AccessDenied",
    "بيإس_انتظار_بروكس": "psutil.wait_procs",
    "بيإس_بروسيس": "psutil.Process",
    "بيإس_بروسيس_إنشاء_وقت": "psutil.Process.create_time",
    "بيإس_بروسيس_اس_قاموس": "psutil.Process.as_dict",
    "بيإس_بروسيس_اسم": "psutil.Process.name",
    "بيإس_بروسيس_افتح_فيليس": "psutil.Process.open_files",
    "بيإس_بروسيس_انتظار": "psutil.Process.wait",
    "بيإس_بروسيس_بارينت": "psutil.Process.parent",
    "بيإس_بروسيس_بارينتس": "psutil.Process.parents",
    "بيإس_بروسيس_بيد": "psutil.Process.ppid",
    "بيإس_بروسيس_تشيلدرين": "psutil.Process.children",
    "بيإس_بروسيس_تكرار": "psutil.process_iter",
    "بيإس_بروسيس_تيرمينات": "psutil.Process.terminate",
    "بيإس_بروسيس_تيرمينال": "psutil.Process.terminal",
    "بيإس_بروسيس_ثريدس": "psutil.Process.threads",
    "بيإس_بروسيس_جيدس": "psutil.Process.gids",
    "بيإس_بروسيس_رليميت": "psutil.Process.rlimit",
    "بيإس_بروسيس_ريسوم": "psutil.Process.resume",
    "بيإس_بروسيس_ستاتوس": "psutil.Process.status",
    "بيإس_بروسيس_سوسبيند": "psutil.Process.suspend",
    "بيإس_بروسيس_سيند_سيجنال": "psutil.Process.send_signal",
    "بيإس_بروسيس_كبو_افينيتي": "psutil.Process.cpu_affinity",
    "بيإس_بروسيس_كبو_بيرسينت": "psutil.Process.cpu_percent",
    "بيإس_بروسيس_كبو_تيميس": "psutil.Process.cpu_times",
    "بيإس_بروسيس_كبو_نوم": "psutil.Process.cpu_num",
    "بيإس_بروسيس_كمدلين": "psutil.Process.cmdline",
    "بيإس_بروسيس_كود": "psutil.Process.cwd",
    "بيإس_بروسيس_كونيكتيونس": "psutil.Process.connections",
    "بيإس_بروسيس_كيل": "psutil.Process.kill",
    "بيإس_بروسيس_ميموري_بيرسينت": "psutil.Process.memory_percent",
    "بيإس_بروسيس_ميموري_فول_معلومات": "psutil.Process.memory_full_info",
    "بيإس_بروسيس_ميموري_مابس": "psutil.Process.memory_maps",
    "بيإس_بروسيس_ميموري_معلومات": "psutil.Process.memory_info",
    "بيإس_بروسيس_نوم_ثريدس": "psutil.Process.num_threads",
    "بيإس_بروسيس_نوم_فدس": "psutil.Process.num_fds",
    "بيإس_بروسيس_نوم_كتكس_سويتشيس": "psutil.Process.num_ctx_switches",
    "بيإس_بروسيس_نيت_كونيكتيونس": "psutil.Process.net_connections",
    "بيإس_بروسيس_نيك": "psutil.Process.nice",
    "بيإس_بروسيس_هل_رونينج": "psutil.Process.is_running",
    "بيإس_بروسيس_وسيرنام": "psutil.Process.username",
    "بيإس_بروسيس_ونيشوت": "psutil.Process.oneshot",
    "بيإس_بروسيس_ويدس": "psutil.Process.uids",
    "بيإس_بروسيس_يكس": "psutil.Process.exe",
    "بيإس_بروسيس_ينفيرون": "psutil.Process.environ",
    "بيإس_بروسيس_يو_كاونتيرس": "psutil.Process.io_counters",
    "بيإس_بروسيس_يونيك": "psutil.Process.ionice",
    "بيإس_بوبين": "psutil.Popen",
    "بيإس_بوبين_انتظار": "psutil.Popen.wait",
    "بيإس_بوت_وقت": "psutil.boot_time",
    "بيإس_بيد_يكسيستس": "psutil.pid_exists",
    "بيإس_بيدس": "psutil.pids",
    "بيإس_خطأ": "psutil.Error",
    "بيإس_ديسك_بارتيتيونس": "psutil.disk_partitions",
    "بيإس_ديسك_وساج": "psutil.disk_usage",
    "بيإس_ديسك_يو_كاونتيرس": "psutil.disk_io_counters",
    "بيإس_زومبي_بروسيس": "psutil.ZombieProcess",
    "بيإس_سواب_ميموري": "psutil.swap_memory",
    "بيإس_سينسورس_باتيري": "psutil.sensors_battery",
    "بيإس_سينسورس_تيمبيراتوريس": "psutil.sensors_temperatures",
    "بيإس_سينسورس_فانس": "psutil.sensors_fans",
    "بيإس_فيرتوال_ميموري": "psutil.virtual_memory",
    "بيإس_كبو_إحصاءات": "psutil.cpu_stats",
    "بيإس_كبو_بيرسينت": "psutil.cpu_percent",
    "بيإس_كبو_تيميس": "psutil.cpu_times",
    "بيإس_كبو_تيميس_بيرسينت": "psutil.cpu_times_percent",
    "بيإس_كبو_عدد": "psutil.cpu_count",
    "بيإس_كبو_فريق": "psutil.cpu_freq",
    "بيإس_مهلة_منتهي": "psutil.TimeoutExpired",
    "بيإس_نو_سوتش_بروسيس": "psutil.NoSuchProcess",
    "بيإس_نيت_كونيكتيونس": "psutil.net_connections",
    "بيإس_نيت_يف_إحصاءات": "psutil.net_if_stats",
    "بيإس_نيت_يف_ادرس": "psutil.net_if_addrs",
    "بيإس_نيت_يو_كاونتيرس": "psutil.net_io_counters",
    "بيإس_هيب_تريم": "psutil.heap_trim",
    "بيإس_هيب_معلومات": "psutil.heap_info",
    "بيإس_وسيرس": "psutil.users",
}

PSUTIL_CONSTS = {
    "بيإس_AF_LINK": "psutil.AF_LINK",
    "بيإس_AIX": "psutil.AIX",
    "بيإس_BSD": "psutil.BSD",
    "بيإس_CONN_CLOSE": "psutil.CONN_CLOSE",
    "بيإس_CONN_CLOSE_WAIT": "psutil.CONN_CLOSE_WAIT",
    "بيإس_CONN_FIN_WAIT1": "psutil.CONN_FIN_WAIT1",
    "بيإس_CONN_FIN_WAIT2": "psutil.CONN_FIN_WAIT2",
    "بيإس_CONN_LAST_ACK": "psutil.CONN_LAST_ACK",
    "بيإس_CONN_NONE": "psutil.CONN_NONE",
    "بيإس_CONN_SYN_RECV": "psutil.CONN_SYN_RECV",
    "بيإس_CONN_SYN_SENT": "psutil.CONN_SYN_SENT",
    "بيإس_CONN_TIME_WAIT": "psutil.CONN_TIME_WAIT",
    "بيإس_CONN_كلوسينج": "psutil.CONN_CLOSING",
    "بيإس_CONN_ليستين": "psutil.CONN_LISTEN",
    "بيإس_CONN_يستابليشيد": "psutil.CONN_ESTABLISHED",
    "بيإس_LINUX": "psutil.LINUX",
    "بيإس_MACOS": "psutil.MACOS",
    "بيإس_NIC_دوبليكس_FULL": "psutil.NIC_DUPLEX_FULL",
    "بيإس_NIC_دوبليكس_HALF": "psutil.NIC_DUPLEX_HALF",
    "بيإس_NIC_دوبليكس_ونكنون": "psutil.NIC_DUPLEX_UNKNOWN",
    "بيإس_OSX": "psutil.OSX",
    "بيإس_POSIX": "psutil.POSIX",
    "بيإس_POWER_TIME_ونكنون": "psutil.POWER_TIME_UNKNOWN",
    "بيإس_POWER_TIME_ونليميتيد": "psutil.POWER_TIME_UNLIMITED",
    "بيإس_RLIM_ينفينيتي": "psutil.RLIM_INFINITY",
    "بيإس_SUNOS": "psutil.SUNOS",
    "بيإس_بروكفس_PATH": "psutil.PROCFS_PATH",
    "بيإس_رليميت_AS": "psutil.RLIMIT_AS",
    "بيإس_رليميت_CORE": "psutil.RLIMIT_CORE",
    "بيإس_رليميت_CPU": "psutil.RLIMIT_CPU",
    "بيإس_رليميت_DATA": "psutil.RLIMIT_DATA",
    "بيإس_رليميت_FSIZE": "psutil.RLIMIT_FSIZE",
    "بيإس_رليميت_LOCKS": "psutil.RLIMIT_LOCKS",
    "بيإس_رليميت_NICE": "psutil.RLIMIT_NICE",
    "بيإس_رليميت_NPROC": "psutil.RLIMIT_NPROC",
    "بيإس_رليميت_RSS": "psutil.RLIMIT_RSS",
    "بيإس_رليميت_STACK": "psutil.RLIMIT_STACK",
    "بيإس_رليميت_رتبريو": "psutil.RLIMIT_RTPRIO",
    "بيإس_رليميت_رتيم": "psutil.RLIMIT_RTTIME",
    "بيإس_رليميت_سيجبيندينج": "psutil.RLIMIT_SIGPENDING",
    "بيإس_رليميت_مسجكويوي": "psutil.RLIMIT_MSGQUEUE",
    "بيإس_رليميت_ميملوك": "psutil.RLIMIT_MEMLOCK",
    "بيإس_رليميت_نوفيل": "psutil.RLIMIT_NOFILE",
    "بيإس_ستاتوس_DEAD": "psutil.STATUS_DEAD",
    "بيإس_ستاتوس_DISK_SLEEP": "psutil.STATUS_DISK_SLEEP",
    "بيإس_ستاتوس_IDLE": "psutil.STATUS_IDLE",
    "بيإس_ستاتوس_باركيد": "psutil.STATUS_PARKED",
    "بيإس_ستاتوس_تراسينج_STOP": "psutil.STATUS_TRACING_STOP",
    "بيإس_ستاتوس_رونينج": "psutil.STATUS_RUNNING",
    "بيإس_ستاتوس_زومبي": "psutil.STATUS_ZOMBIE",
    "بيإس_ستاتوس_ستوبيد": "psutil.STATUS_STOPPED",
    "بيإس_ستاتوس_سليبينج": "psutil.STATUS_SLEEPING",
    "بيإس_ستاتوس_لوكيد": "psutil.STATUS_LOCKED",
    "بيإس_ستاتوس_واكينج": "psutil.STATUS_WAKING",
    "بيإس_ستاتوس_ويتينج": "psutil.STATUS_WAITING",
    "بيإس_فريبسد": "psutil.FREEBSD",
    "بيإس_نوافذ": "psutil.WINDOWS",
    "بيإس_نيتبسد": "psutil.NETBSD",
    "بيإس_وبينبسد": "psutil.OPENBSD",
    "بيإس_يوبريو_CLASS_BE": "psutil.IOPRIO_CLASS_BE",
    "بيإس_يوبريو_CLASS_IDLE": "psutil.IOPRIO_CLASS_IDLE",
    "بيإس_يوبريو_CLASS_NONE": "psutil.IOPRIO_CLASS_NONE",
    "بيإس_يوبريو_CLASS_RT": "psutil.IOPRIO_CLASS_RT",
}

IMPORT_MODULES = ['psutil']
IMPORT_CHECK = r"(?<![\w.])(?:psutil)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PSUTIL_HELP = [
    "# psutil - مراقبة العمليات والنظام",
]

_PSUTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _psutil_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PSUTIL_CONSTS:
        return PSUTIL_CONSTS[word]
    if word in PSUTIL_FUNCS:
        return PSUTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PSUTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PSUTIL_TOKEN.sub(_psutil_replace, text)
