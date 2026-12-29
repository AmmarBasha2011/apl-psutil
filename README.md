Last updated: 2026-11-29

# مكتبة psutil للغة APL

مراقبة العمليات والنظام. كلمات عربية للغة APL تلف حزمة Python الحقيقية `psutil`.

## التثبيت

```
عمار مكتبة تحميل psutil
```

أو من داخل مشروعك:

```apl
استورد psutil
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `psutil`، فلازم تكون متسطبة:

```
pip install psutil
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 77، الثوابت: 63).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيإس_اكسيس_دينيد` | `psutil.AccessDenied` | دالة |
| `بيإس_انتظار_بروكس` | `psutil.wait_procs` | دالة |
| `بيإس_بروسيس` | `psutil.Process` | دالة |
| `بيإس_بروسيس_إنشاء_وقت` | `psutil.Process.create_time` | دالة |
| `بيإس_بروسيس_اس_قاموس` | `psutil.Process.as_dict` | دالة |
| `بيإس_بروسيس_اسم` | `psutil.Process.name` | دالة |
| `بيإس_بروسيس_افتح_فيليس` | `psutil.Process.open_files` | دالة |
| `بيإس_بروسيس_انتظار` | `psutil.Process.wait` | دالة |
| `بيإس_بروسيس_بارينت` | `psutil.Process.parent` | دالة |
| `بيإس_بروسيس_بارينتس` | `psutil.Process.parents` | دالة |
| `بيإس_بروسيس_بيد` | `psutil.Process.ppid` | دالة |
| `بيإس_بروسيس_تشيلدرين` | `psutil.Process.children` | دالة |
| `بيإس_بروسيس_تكرار` | `psutil.process_iter` | دالة |
| `بيإس_بروسيس_تيرمينات` | `psutil.Process.terminate` | دالة |
| `بيإس_بروسيس_تيرمينال` | `psutil.Process.terminal` | دالة |
| `بيإس_بروسيس_ثريدس` | `psutil.Process.threads` | دالة |
| `بيإس_بروسيس_جيدس` | `psutil.Process.gids` | دالة |
| `بيإس_بروسيس_رليميت` | `psutil.Process.rlimit` | دالة |
| `بيإس_بروسيس_ريسوم` | `psutil.Process.resume` | دالة |
| `بيإس_بروسيس_ستاتوس` | `psutil.Process.status` | دالة |
| `بيإس_بروسيس_سوسبيند` | `psutil.Process.suspend` | دالة |
| `بيإس_بروسيس_سيند_سيجنال` | `psutil.Process.send_signal` | دالة |
| `بيإس_بروسيس_كبو_افينيتي` | `psutil.Process.cpu_affinity` | دالة |
| `بيإس_بروسيس_كبو_بيرسينت` | `psutil.Process.cpu_percent` | دالة |
| `بيإس_بروسيس_كبو_تيميس` | `psutil.Process.cpu_times` | دالة |
| `بيإس_بروسيس_كبو_نوم` | `psutil.Process.cpu_num` | دالة |
| `بيإس_بروسيس_كمدلين` | `psutil.Process.cmdline` | دالة |
| `بيإس_بروسيس_كود` | `psutil.Process.cwd` | دالة |
| `بيإس_بروسيس_كونيكتيونس` | `psutil.Process.connections` | دالة |
| `بيإس_بروسيس_كيل` | `psutil.Process.kill` | دالة |
| `بيإس_بروسيس_ميموري_بيرسينت` | `psutil.Process.memory_percent` | دالة |
| `بيإس_بروسيس_ميموري_فول_معلومات` | `psutil.Process.memory_full_info` | دالة |
| `بيإس_بروسيس_ميموري_مابس` | `psutil.Process.memory_maps` | دالة |
| `بيإس_بروسيس_ميموري_معلومات` | `psutil.Process.memory_info` | دالة |
| `بيإس_بروسيس_نوم_ثريدس` | `psutil.Process.num_threads` | دالة |
| `بيإس_بروسيس_نوم_فدس` | `psutil.Process.num_fds` | دالة |
| `بيإس_بروسيس_نوم_كتكس_سويتشيس` | `psutil.Process.num_ctx_switches` | دالة |
| `بيإس_بروسيس_نيت_كونيكتيونس` | `psutil.Process.net_connections` | دالة |
| `بيإس_بروسيس_نيك` | `psutil.Process.nice` | دالة |
| `بيإس_بروسيس_هل_رونينج` | `psutil.Process.is_running` | دالة |
| `بيإس_بروسيس_وسيرنام` | `psutil.Process.username` | دالة |
| `بيإس_بروسيس_ونيشوت` | `psutil.Process.oneshot` | دالة |
| `بيإس_بروسيس_ويدس` | `psutil.Process.uids` | دالة |
| `بيإس_بروسيس_يكس` | `psutil.Process.exe` | دالة |
| `بيإس_بروسيس_ينفيرون` | `psutil.Process.environ` | دالة |
| `بيإس_بروسيس_يو_كاونتيرس` | `psutil.Process.io_counters` | دالة |
| `بيإس_بروسيس_يونيك` | `psutil.Process.ionice` | دالة |
| `بيإس_بوبين` | `psutil.Popen` | دالة |
| `بيإس_بوبين_انتظار` | `psutil.Popen.wait` | دالة |
| `بيإس_بوت_وقت` | `psutil.boot_time` | دالة |
| `بيإس_بيد_يكسيستس` | `psutil.pid_exists` | دالة |
| `بيإس_بيدس` | `psutil.pids` | دالة |
| `بيإس_خطأ` | `psutil.Error` | دالة |
| `بيإس_ديسك_بارتيتيونس` | `psutil.disk_partitions` | دالة |
| `بيإس_ديسك_وساج` | `psutil.disk_usage` | دالة |
| `بيإس_ديسك_يو_كاونتيرس` | `psutil.disk_io_counters` | دالة |
| `بيإس_زومبي_بروسيس` | `psutil.ZombieProcess` | دالة |
| `بيإس_سواب_ميموري` | `psutil.swap_memory` | دالة |
| `بيإس_سينسورس_باتيري` | `psutil.sensors_battery` | دالة |
| `بيإس_سينسورس_تيمبيراتوريس` | `psutil.sensors_temperatures` | دالة |
| `بيإس_سينسورس_فانس` | `psutil.sensors_fans` | دالة |
| `بيإس_فيرتوال_ميموري` | `psutil.virtual_memory` | دالة |
| `بيإس_كبو_إحصاءات` | `psutil.cpu_stats` | دالة |
| `بيإس_كبو_بيرسينت` | `psutil.cpu_percent` | دالة |
| `بيإس_كبو_تيميس` | `psutil.cpu_times` | دالة |
| `بيإس_كبو_تيميس_بيرسينت` | `psutil.cpu_times_percent` | دالة |
| `بيإس_كبو_عدد` | `psutil.cpu_count` | دالة |
| `بيإس_كبو_فريق` | `psutil.cpu_freq` | دالة |
| `بيإس_مهلة_منتهي` | `psutil.TimeoutExpired` | دالة |
| `بيإس_نو_سوتش_بروسيس` | `psutil.NoSuchProcess` | دالة |
| `بيإس_نيت_كونيكتيونس` | `psutil.net_connections` | دالة |
| `بيإس_نيت_يف_إحصاءات` | `psutil.net_if_stats` | دالة |
| `بيإس_نيت_يف_ادرس` | `psutil.net_if_addrs` | دالة |
| `بيإس_نيت_يو_كاونتيرس` | `psutil.net_io_counters` | دالة |
| `بيإس_هيب_تريم` | `psutil.heap_trim` | دالة |
| `بيإس_هيب_معلومات` | `psutil.heap_info` | دالة |
| `بيإس_وسيرس` | `psutil.users` | دالة |
| `بيإس_AF_LINK` | `psutil.AF_LINK` | ثابت |
| `بيإس_AIX` | `psutil.AIX` | ثابت |
| `بيإس_BSD` | `psutil.BSD` | ثابت |
| `بيإس_CONN_CLOSE` | `psutil.CONN_CLOSE` | ثابت |
| `بيإس_CONN_CLOSE_WAIT` | `psutil.CONN_CLOSE_WAIT` | ثابت |
| `بيإس_CONN_FIN_WAIT1` | `psutil.CONN_FIN_WAIT1` | ثابت |
| `بيإس_CONN_FIN_WAIT2` | `psutil.CONN_FIN_WAIT2` | ثابت |
| `بيإس_CONN_LAST_ACK` | `psutil.CONN_LAST_ACK` | ثابت |
| `بيإس_CONN_NONE` | `psutil.CONN_NONE` | ثابت |
| `بيإس_CONN_SYN_RECV` | `psutil.CONN_SYN_RECV` | ثابت |
| `بيإس_CONN_SYN_SENT` | `psutil.CONN_SYN_SENT` | ثابت |
| `بيإس_CONN_TIME_WAIT` | `psutil.CONN_TIME_WAIT` | ثابت |
| `بيإس_CONN_كلوسينج` | `psutil.CONN_CLOSING` | ثابت |
| `بيإس_CONN_ليستين` | `psutil.CONN_LISTEN` | ثابت |
| `بيإس_CONN_يستابليشيد` | `psutil.CONN_ESTABLISHED` | ثابت |
| `بيإس_LINUX` | `psutil.LINUX` | ثابت |
| `بيإس_MACOS` | `psutil.MACOS` | ثابت |
| `بيإس_NIC_دوبليكس_FULL` | `psutil.NIC_DUPLEX_FULL` | ثابت |
| `بيإس_NIC_دوبليكس_HALF` | `psutil.NIC_DUPLEX_HALF` | ثابت |
| `بيإس_NIC_دوبليكس_ونكنون` | `psutil.NIC_DUPLEX_UNKNOWN` | ثابت |
| `بيإس_OSX` | `psutil.OSX` | ثابت |
| `بيإس_POSIX` | `psutil.POSIX` | ثابت |
| `بيإس_POWER_TIME_ونكنون` | `psutil.POWER_TIME_UNKNOWN` | ثابت |
| `بيإس_POWER_TIME_ونليميتيد` | `psutil.POWER_TIME_UNLIMITED` | ثابت |
| `بيإس_RLIM_ينفينيتي` | `psutil.RLIM_INFINITY` | ثابت |
| `بيإس_SUNOS` | `psutil.SUNOS` | ثابت |
| `بيإس_بروكفس_PATH` | `psutil.PROCFS_PATH` | ثابت |
| `بيإس_رليميت_AS` | `psutil.RLIMIT_AS` | ثابت |
| `بيإس_رليميت_CORE` | `psutil.RLIMIT_CORE` | ثابت |
| `بيإس_رليميت_CPU` | `psutil.RLIMIT_CPU` | ثابت |
| `بيإس_رليميت_DATA` | `psutil.RLIMIT_DATA` | ثابت |
| `بيإس_رليميت_FSIZE` | `psutil.RLIMIT_FSIZE` | ثابت |
| `بيإس_رليميت_LOCKS` | `psutil.RLIMIT_LOCKS` | ثابت |
| `بيإس_رليميت_NICE` | `psutil.RLIMIT_NICE` | ثابت |
| `بيإس_رليميت_NPROC` | `psutil.RLIMIT_NPROC` | ثابت |
| `بيإس_رليميت_RSS` | `psutil.RLIMIT_RSS` | ثابت |
| `بيإس_رليميت_STACK` | `psutil.RLIMIT_STACK` | ثابت |
| `بيإس_رليميت_رتبريو` | `psutil.RLIMIT_RTPRIO` | ثابت |
| `بيإس_رليميت_رتيم` | `psutil.RLIMIT_RTTIME` | ثابت |
| `بيإس_رليميت_سيجبيندينج` | `psutil.RLIMIT_SIGPENDING` | ثابت |
| `بيإس_رليميت_مسجكويوي` | `psutil.RLIMIT_MSGQUEUE` | ثابت |
| `بيإس_رليميت_ميملوك` | `psutil.RLIMIT_MEMLOCK` | ثابت |
| `بيإس_رليميت_نوفيل` | `psutil.RLIMIT_NOFILE` | ثابت |
| `بيإس_ستاتوس_DEAD` | `psutil.STATUS_DEAD` | ثابت |
| `بيإس_ستاتوس_DISK_SLEEP` | `psutil.STATUS_DISK_SLEEP` | ثابت |
| `بيإس_ستاتوس_IDLE` | `psutil.STATUS_IDLE` | ثابت |
| `بيإس_ستاتوس_باركيد` | `psutil.STATUS_PARKED` | ثابت |
| `بيإس_ستاتوس_تراسينج_STOP` | `psutil.STATUS_TRACING_STOP` | ثابت |
| `بيإس_ستاتوس_رونينج` | `psutil.STATUS_RUNNING` | ثابت |
| `بيإس_ستاتوس_زومبي` | `psutil.STATUS_ZOMBIE` | ثابت |
| `بيإس_ستاتوس_ستوبيد` | `psutil.STATUS_STOPPED` | ثابت |
| `بيإس_ستاتوس_سليبينج` | `psutil.STATUS_SLEEPING` | ثابت |
| `بيإس_ستاتوس_لوكيد` | `psutil.STATUS_LOCKED` | ثابت |
| `بيإس_ستاتوس_واكينج` | `psutil.STATUS_WAKING` | ثابت |
| `بيإس_ستاتوس_ويتينج` | `psutil.STATUS_WAITING` | ثابت |
| `بيإس_فريبسد` | `psutil.FREEBSD` | ثابت |
| `بيإس_نوافذ` | `psutil.WINDOWS` | ثابت |
| `بيإس_نيتبسد` | `psutil.NETBSD` | ثابت |
| `بيإس_وبينبسد` | `psutil.OPENBSD` | ثابت |
| `بيإس_يوبريو_CLASS_BE` | `psutil.IOPRIO_CLASS_BE` | ثابت |
| `بيإس_يوبريو_CLASS_IDLE` | `psutil.IOPRIO_CLASS_IDLE` | ثابت |
| `بيإس_يوبريو_CLASS_NONE` | `psutil.IOPRIO_CLASS_NONE` | ثابت |
| `بيإس_يوبريو_CLASS_RT` | `psutil.IOPRIO_CLASS_RT` | ثابت |
