#!/usr/bin/env python3
"""
22-Page Dual-Style Data for Linux & Shell Mastery (English, Hindi, Gujarati).
"""


def _cta(lang: str) -> dict:
    if lang == "hi":
        return {
            "type": "free_cta",
            "badge": "5-पेज फ्री प्रिव्यू पूरा हुआ",
            "headline": "पेज 1–5 पसंद आए? सिर्फ ₹22 में सभी 22 पेजेस अनलॉक करें!",
            "sub": "पेज 6–22 तुरंत पाएं: chmod/chown, grep/awk/sed, systemd, ufw फायरवॉल, SSH कीज़, Docker बेसिक्स, Cron जॉब्स व टॉप 10 Linux इंटरव्यू Q&A।",
            "btn_text": "पूरे 22 पेजेस अनलॉक करें — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=linux&plan=cheatsheet&lang=hi",
        }
    if lang == "gu":
        return {
            "type": "free_cta",
            "badge": "5-પેજ ફ્રી પ્રિવ્યુ પૂર્ણ",
            "headline": "પેજ 1–5 ગમ્યા? માત્ર ₹22 માં બધા 22 પેજ અનલોક કરો!",
            "sub": "પેજ 6–22 તરત મેળવો: chmod/chown, grep/awk/sed, systemd, ufw ફાયરવોલ, SSH કીઝ, Docker બેઝિક્સ, Cron જોબ્સ અને ટોપ 10 Linux ઇન્ટરવ્યુ Q&A.",
            "btn_text": "બધા 22 પેજ અનલોક કરો — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=linux&plan=cheatsheet&lang=gu",
        }
    return {
        "type": "free_cta",
        "badge": "5-PAGE FREE PREVIEW COMPLETE",
        "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
        "sub": "Get Pages 6–22 instantly: chmod/chown permissions, grep/awk/sed pipelines, systemd services, ufw firewall, SSH keys, Docker & Top 10 Linux Interview Q&A.",
        "btn_text": "Unlock Full 22 Pages — ₹22 →",
        "url": "https://rtechlab.vercel.app/notes?book=linux&plan=cheatsheet",
    }


def _pages_en() -> list:
    return [
        {"page": 1, "type": "cover", "title": "Linux & Shell Mastery"},
        {
            "page": 2,
            "kicker": "Page 02 · Complete Syllabus",
            "title": "Full 22-Page Index & DevOps Roadmap",
            "subtitle": "22 Pages · ₹1 Per Page · Everything Needed for SysAdmin, Cloud & DevOps Interviews",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Part 1: Core CLI, Files & Permissions (Pages 1–11)",
                    "left_headers": ["Page", "Topic Covered"],
                    "left_rows": [
                        ["01", "<b>Official Cover</b> — Linux & Shell Desk Edition"],
                        ["02", "<b>Full 22-Page Index</b> & DevOps Career Map"],
                        ["03", "<b>Linux Architecture:</b> Kernel, Shell & Distros"],
                        ["04", "<b>FHS Directory Tree:</b> /etc, /var, /opt, /proc"],
                        ["05", "<b>Essential File & Nav Commands</b> (Free Finale)"],
                        ["06", "<b>Viewing, Finding & Searching:</b> grep, find, locate"],
                        ["07", "<b>Users, Groups & sudo</b> (/etc/passwd & shadow)"],
                        ["08", "<b>Permissions Mastery:</b> chmod (755/644) & chown"],
                        ["09", "<b>Pipes, Redirection & Streams</b> (stdin/stdout/2>&1)"],
                        ["10", "<b>Text Processing:</b> awk, sed, cut, sort, uniq"],
                        ["11", "<b>Process & Memory:</b> ps, top, htop, kill, nice"],
                    ],
                    "right_title": "Part 2: Networking, Services & Scripting (Pages 12–22)",
                    "right_headers": ["Page", "Topic Covered"],
                    "right_rows": [
                        ["12", "<b>Disk & Storage:</b> df, du, lsblk, mount, fstab"],
                        ["13", "<b>Package Managers:</b> apt, dnf, snap & tar/gzip"],
                        ["14", "<b>systemd Services & Logs:</b> systemctl & journalctl"],
                        ["15", "<b>Linux Networking:</b> ip, ss, curl, dig, traceroute"],
                        ["16", "<b>SSH Keys, SCP, rsync</b> & Remote Tunneling"],
                        ["17", "<b>Firewall & Security:</b> ufw, iptables & fail2ban"],
                        ["18", "<b>Bash Scripting:</b> Variables, Loops, If & Exit Codes"],
                        ["19", "<b>Cron Jobs & Timers:</b> Automating Daily Backups"],
                        ["20", "<b>Docker & Git Basics</b> on Linux Production Servers"],
                        ["21", "<b>Top 12 Linux Mistakes</b> & Instant Rescue Fixes"],
                        ["22", "<b>Top 10 Interview Q&A</b> + Author & QR Desk"],
                    ],
                },
                {
                    "type": "flow",
                    "title": "4-Stage Linux Mastery Path",
                    "steps": [
                        ("1. CLI & Files", "ls, cd, cp, find, grep"),
                        ("2. Users & Perms", "chmod, chown, sudoers"),
                        ("3. Server Ops", "systemctl, ss, ufw, SSH"),
                        ("4. Automation", "Bash, Cron & Docker"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Career Roles Unlocked After Mastering These 22 Pages",
                    "headers": ["Job Role", "Daily Linux Skills Used", "Avg. Starting CTC (India)"],
                    "rows": [
                        ["<b>Linux System Admin</b>", "systemd, LVM, SSH, ufw, cron, log triage", "₹3.5 – ₹6.5 LPA"],
                        ["<b>Cloud / DevOps Engineer</b>", "Bash, Docker, SSH keys, Nginx, AWS EC2 CLI", "₹5.0 – ₹10.0 LPA"],
                        ["<b>SOC / Security Analyst</b>", "grep/awk log hunting, ss ports, file permissions", "₹4.0 – ₹8.0 LPA"],
                    ],
                },
            ],
        },
        {
            "page": 3,
            "kicker": "Page 03 · Architecture",
            "title": "Linux Architecture: Kernel, Shell & Distributions",
            "subtitle": "How hardware talks to the Linux Kernel and how your Bash/Zsh shell executes commands.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "flow",
                    "title": "4-Layer Linux Execution Stack",
                    "steps": [
                        ("1. User / CLI", "Terminal & Bash/Zsh"),
                        ("2. Shell", "Parses command & PATH"),
                        ("3. Kernel", "CPU, RAM, Disk, Net drivers"),
                        ("4. Hardware", "Bare-metal or Cloud VM"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Major Linux Families & Real-World Use Cases",
                    "headers": ["Family", "Distros", "Package Tool", "Best Used For"],
                    "rows": [
                        ["<b>Debian</b>", "Ubuntu, Debian, Kali", "<code>apt</code> / <code>dpkg</code>", "Cloud VMs, DevOps, Cyber Security"],
                        ["<b>Red Hat</b>", "RHEL, Rocky, Alma, Fedora", "<code>dnf</code> / <code>rpm</code>", "Enterprise Banking & Telecom Servers"],
                        ["<b>Alpine</b>", "Alpine Linux (5 MB!)", "<code>apk</code>", "Lightweight Docker Containers"],
                        ["<b>Arch</b>", "Arch, Manjaro", "<code>pacman</code>", "Bleeding-edge developer workstations"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Everything in Linux is a File",
                    "text": "Devices (<code>/dev/sda</code>), processes (<code>/proc/1234</code>), and sockets all behave like files — meaning the same tools (<code>cat</code>, <code>grep</code>, <code>ls</code>) work everywhere!",
                },
            ],
        },
        {
            "page": 4,
            "kicker": "Page 04 · Directory Tree",
            "title": "FHS Directory Structure (/etc, /var, /opt, /proc)",
            "subtitle": "Know exactly where configs, logs, binaries, and user files live on every Linux server.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "The 12 Essential Linux Directories (Filesystem Hierarchy Standard)",
                    "headers": ["Path", "Purpose", "Real File Example"],
                    "rows": [
                        ["<code>/</code>", "Root of entire filesystem", "Top-level tree"],
                        ["<code>/home</code>", "Personal folders for regular users", "<code>/home/rahul/notes</code>"],
                        ["<code>/root</code>", "Home directory of root superuser", "<code>/root/.ssh</code>"],
                        ["<code>/etc</code>", "System & app configuration files", "<code>/etc/nginx/nginx.conf</code>"],
                        ["<code>/var/log</code>", "System, auth & web server logs", "<code>/var/log/syslog</code>"],
                        ["<code>/bin &amp; /usr/bin</code>", "Essential user command binaries", "<code>/usr/bin/python3</code>"],
                        ["<code>/sbin</code>", "System admin binaries (root)", "<code>/sbin/iptables</code>"],
                        ["<code>/tmp</code>", "Temporary files (cleared on reboot)", "<code>/tmp/cache.lock</code>"],
                        ["<code>/opt</code>", "Third-party / custom software", "<code>/opt/tomcat</code>"],
                        ["<code>/dev</code>", "Hardware device files", "<code>/dev/nvme0n1</code>"],
                        ["<code>/proc</code>", "Virtual RAM/CPU kernel info", "<code>/proc/cpuinfo</code>"],
                        ["<code>/mnt &amp; /media</code>", "Mounted drives &amp; USB sticks", "<code>/mnt/backup</code>"],
                    ],
                },
            ],
        },
        {
            "page": 5,
            "kicker": "Page 05 · Core CLI (Free Finale)",
            "title": "Essential File, Navigation & Terminal Shortcuts",
            "subtitle": "Master daily file operations and Bash keyboard shortcuts to work 3x faster.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Daily File & Directory Commands",
                    "left_headers": ["Command", "Action"],
                    "left_rows": [
                        ["<code>pwd / ls -lah</code>", "Print path / list all + sizes"],
                        ["<code>cd - / cd ~</code>", "Prev dir / Home dir"],
                        ["<code>mkdir -p a/b/c</code>", "Create nested folders"],
                        ["<code>cp -r / mv</code>", "Copy folder / Move or Rename"],
                        ["<code>rm -rf dir/</code>", "Force delete (Careful!)"],
                        ["<code>touch file.txt</code>", "Create empty file / timestamp"],
                    ],
                    "right_title": "Bash Terminal Power Shortcuts",
                    "right_headers": ["Shortcut", "Action"],
                    "right_rows": [
                        ["<code>Tab</code> (2x)", "Auto-complete command/path"],
                        ["<code>Ctrl + R</code>", "Search command history!"],
                        ["<code>Ctrl + C / D</code>", "Kill process / Exit shell"],
                        ["<code>Ctrl + L</code>", "Clear terminal screen"],
                        ["<code>Ctrl + A / E</code>", "Jump to start / end of line"],
                        ["<code>!!</code> / <code>sudo !!</code>", "Re-run last cmd with sudo"],
                    ],
                },
                {"type": "free_cta"},
            ],
        },
        {
            "page": 6,
            "kicker": "Page 06 · Search & Inspection",
            "title": "Viewing Files, grep, find & locate Mastery",
            "subtitle": "Search gigabytes of logs and millions of files in milliseconds.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "File Inspection & Search Toolkit",
                    "headers": ["Command", "Example", "What It Does"],
                    "rows": [
                        ["<code>cat / less</code>", "<code>less /var/log/auth.log</code>", "Scroll huge files without loading all to RAM"],
                        ["<code>head / tail -f</code>", "<code>tail -f /var/log/nginx/error.log</code>", "Watch live incoming server logs in real time"],
                        ["<code>grep -rnw</code>", "<code>grep -rnwi 'error' /var/log/</code>", "Case-insensitive recursive search with line numbers"],
                        ["<code>find</code>", "<code>find /var -name '*.log' -size +50M</code>", "Find log files larger than 50 MB"],
                        ["<code>find -mtime</code>", "<code>find /tmp -mtime +7 -delete</code>", "Delete temp files older than 7 days"],
                        ["<code>wc -l</code>", "<code>cat access.log | wc -l</code>", "Count total lines / requests"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Pro Tip: tail -f + grep",
                    "text": "Run <code>tail -f /var/log/syslog | grep --line-buffered -i 'fail'</code> to watch ONLY live failure events scroll across your terminal!",
                },
            ],
        },
        {
            "page": 7,
            "kicker": "Page 07 · Identity & Access",
            "title": "Users, Groups, /etc/passwd & sudo Mastery",
            "subtitle": "Manage Linux accounts, password policies, and least-privilege sudo access safely.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "User & Group Management Commands",
                    "headers": ["Command", "Purpose", "Key Flags"],
                    "rows": [
                        ["<code>whoami / id</code>", "Show current user, UID & GIDs", "<code>id rahul</code>"],
                        ["<code>useradd -m -s</code>", "Create user with home & bash", "<code>sudo useradd -m -s /bin/bash dev</code>"],
                        ["<code>passwd dev</code>", "Set or reset user password", "<code>passwd -l dev</code> (lock account)"],
                        ["<code>usermod -aG</code>", "Add user to secondary group", "<code>sudo usermod -aG docker,sudo dev</code>"],
                        ["<code>visudo</code>", "Safely edit <code>/etc/sudoers</code>", "Syntax-checks before saving!"],
                        ["<code>su - dev</code>", "Switch user with full login env", "<code>sudo -i</code> for root shell"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Never Forget -a in usermod -aG!",
                    "text": "Running <code>usermod -G docker dev</code> WITHOUT <code>-a</code> (append) removes the user from all other groups including <code>sudo</code>!",
                },
            ],
        },
        {
            "page": 8,
            "kicker": "Page 08 · Permissions",
            "title": "Linux Permissions: chmod (755/644) & chown",
            "subtitle": "Decode rwxr-xr-x in 10 seconds and fix 'Permission Denied' errors forever.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Octal Permission Calculator (Read=4, Write=2, Execute=1)",
                    "headers": ["Octal", "Symbolic", "Who Gets What?", "Common Use"],
                    "rows": [
                        ["<code>777</code>", "<code>rwxrwxrwx</code>", "Everyone can read, write, exec", "❌ NEVER use on production!"],
                        ["<code>755</code>", "<code>rwxr-xr-x</code>", "Owner: full · Group/Others: r+x", "Scripts, folders, <code>/var/www</code>"],
                        ["<code>644</code>", "<code>rw-r--r--</code>", "Owner: r+w · Group/Others: read", "HTML, config & text files"],
                        ["<code>600</code>", "<code>rw-------</code>", "Owner: r+w · Everyone else: NONE", "SSH private keys (<code>id_rsa</code>)"],
                        ["<code>400</code>", "<code>r--------</code>", "Owner: read-only", "AWS <code>.pem</code> key files"],
                    ],
                },
                {
                    "type": "table",
                    "title": "chmod & chown Real Examples",
                    "headers": ["Command", "Effect"],
                    "rows": [
                        ["<code>chmod +x deploy.sh</code>", "Make shell script executable"],
                        ["<code>chmod -R 755 /var/www/app</code>", "Apply 755 recursively to folder"],
                        ["<code>chown www-data:www-data index.php</code>", "Change owner & group to Nginx/Apache user"],
                    ],
                },
            ],
        },
        {
            "page": 9,
            "kicker": "Page 09 · Streams & Pipes",
            "title": "Pipes (|), Redirection (>, >>) & File Descriptors",
            "subtitle": "Chain small Linux commands into powerful data pipelines.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Standard Streams & Redirection Operators",
                    "headers": ["Operator / FD", "Meaning", "Example"],
                    "rows": [
                        ["<code>0 (stdin)</code>", "Standard input from keyboard/file", "<code>sort &lt; names.txt</code>"],
                        ["<code>1 (stdout)</code> &gt;", "Overwrite file with output", "<code>ls -l &gt; list.txt</code>"],
                        ["<code>&gt;&gt;</code>", "Append output to end of file", "<code>echo 'done' &gt;&gt; app.log</code>"],
                        ["<code>2 (stderr)</code> 2&gt;", "Redirect error messages only", "<code>find / 2&gt;/dev/null</code>"],
                        ["<code>&amp;&gt;</code> or <code>2&gt;&amp;1</code>", "Combine stdout + stderr together", "<code>./run.sh &gt; out.log 2&gt;&amp;1</code>"],
                        ["<code>|</code> (Pipe)", "Send stdout of cmd1 to stdin of cmd2", "<code>ps aux | grep nginx</code>"],
                        ["<code>tee</code>", "Print to screen AND save to file", "<code>df -h | tee disk.txt</code>"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Did You Know?</b> <code>/dev/null</code> is the Linux black hole — anything redirected there (<code>2&gt;/dev/null</code>) is discarded silently!",
                },
            ],
        },
        {
            "page": 10,
            "kicker": "Page 10 · Text Processing",
            "title": "Text Processing Power: awk, sed, cut, sort & uniq",
            "subtitle": "Parse CSVs, server logs, and configs directly in the terminal without Python.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top 6 Text-Processing One-Liners",
                    "headers": ["Tool", "One-Liner Command", "What It Extracts / Modifies"],
                    "rows": [
                        ["<code>awk</code>", "<code>awk '{print $1, $7}' access.log</code>", "Print 1st (IP) &amp; 7th (URL) columns"],
                        ["<code>sed</code>", "<code>sed -i 's/http:/https:/g' site.conf</code>", "In-place find &amp; replace in config"],
                        ["<code>cut</code>", "<code>cut -d':' -f1 /etc/passwd</code>", "Extract all usernames (delimiter :)"],
                        ["<code>sort | uniq -c</code>", "<code>sort ips.txt | uniq -c | sort -nr</code>", "Top IPs ranked by request count!"],
                        ["<code>tr</code>", "<code>tr 'a-z' 'A-Z' &lt; file.txt</code>", "Convert lowercase text to UPPERCASE"],
                        ["<code>jq</code>", "<code>curl -s api | jq '.data[0].id'</code>", "Pretty-print &amp; query JSON APIs"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "SOC Analyst Favorite: Top 5 Attacking IPs in 1 Line",
                    "text": "<code>awk '{print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -nr | head -5</code>",
                },
            ],
        },
        {
            "page": 11,
            "kicker": "Page 11 · Processes",
            "title": "Process & Memory Management: ps, top, htop & kill",
            "subtitle": "Spot CPU spikes, zombie processes, and memory leaks on live servers.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Process Monitoring & Signal Control",
                    "headers": ["Command", "Action", "When to Use"],
                    "rows": [
                        ["<code>ps aux | grep node</code>", "List all running processes + PID", "Find PID of hung app"],
                        ["<code>top / htop</code>", "Live CPU, RAM &amp; Load Average", "Interactive system triage"],
                        ["<code>free -h</code>", "Show RAM, Buffers/Cache &amp; Swap", "Check OOM / memory pressure"],
                        ["<code>kill -15 PID</code> (SIGTERM)", "Graceful stop (saves state)", "Always try this FIRST!"],
                        ["<code>kill -9 PID</code> (SIGKILL)", "Immediate force kill", "Only if SIGTERM hangs"],
                        ["<code>nohup cmd &amp;</code> / <code>tmux</code>", "Keep job running after SSH logout", "Long backups &amp; builds"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Did You Know?</b> In <code>free -h</code>, look at the <b>available</b> column (not just <i>free</i>) — Linux uses spare RAM for disk caching and frees it automatically when apps need it.",
                },
            ],
        },
        {
            "page": 12,
            "kicker": "Page 12 · Disk & Storage",
            "title": "Disk Usage, Partitions & Mounting: df, du & lsblk",
            "subtitle": "Find what filled 100% of your root disk in 15 seconds.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential Disk & Filesystem Commands",
                    "headers": ["Command", "Example", "Purpose"],
                    "rows": [
                        ["<code>df -h</code>", "<code>df -hT</code>", "Show mounted disk % full &amp; filesystem type"],
                        ["<code>du -sh *</code>", "<code>du -sh /var/* | sort -h</code>", "Find which folder is eating gigabytes!"],
                        ["<code>lsblk</code>", "<code>lsblk -f</code>", "Tree view of physical disks, partitions &amp; UUIDs"],
                        ["<code>mount / umount</code>", "<code>sudo mount /dev/sdb1 /mnt/data</code>", "Attach drive to directory"],
                        ["<code>/etc/fstab</code>", "<code>UUID=... /mnt/data ext4 defaults 0 2</code>", "Auto-mount drives on boot"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "df -h Shows 100% Full But du -sh Doesn't?",
                    "text": "A running process is still holding an open deleted log file! Run <code>sudo lsof +L1</code> to find the PID and restart that service to reclaim space.",
                },
            ],
        },
        {
            "page": 13,
            "kicker": "Page 13 · Packages & Archives",
            "title": "Package Managers (apt/dnf) & tar/gzip Archives",
            "subtitle": "Install, update, verify, and compress software & backups cleanly.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "APT (Ubuntu/Debian) & DNF (RHEL)",
                    "left_headers": ["Action", "Command"],
                    "left_rows": [
                        ["Update index", "<code>sudo apt update</code>"],
                        ["Upgrade pkgs", "<code>sudo apt upgrade -y</code>"],
                        ["Install pkg", "<code>sudo apt install nginx -y</code>"],
                        ["Remove + cfg", "<code>sudo apt purge nginx</code>"],
                        ["RHEL install", "<code>sudo dnf install httpd -y</code>"],
                    ],
                    "right_title": "tar & zip Compression",
                    "right_headers": ["Action", "Command"],
                    "right_rows": [
                        ["Create .tar.gz", "<code>tar -czvf app.tar.gz app/</code>"],
                        ["Extract .tar.gz", "<code>tar -xzvf app.tar.gz</code>"],
                        ["List contents", "<code>tar -ztvf app.tar.gz</code>"],
                        ["Create .zip", "<code>zip -r site.zip site/</code>"],
                        ["Unzip archive", "<code>unzip site.zip -d out/</code>"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Memory Trick for tar:</b> <code>-czvf</code> = <b>C</b>reate <b>Z</b>ip <b>V</b>erbose <b>F</b>ile · <code>-xzvf</code> = e<b>X</b>tract <b>Z</b>ip <b>V</b>erbose <b>F</b>ile!",
                },
            ],
        },
        {
            "page": 14,
            "kicker": "Page 14 · Services & Logs",
            "title": "systemd Services (systemctl) & journalctl Logs",
            "subtitle": "Start, enable on boot, debug crashed services, and read structured logs.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "systemctl & journalctl Cheat Sheet",
                    "headers": ["Command", "What It Does"],
                    "rows": [
                        ["<code>sudo systemctl status nginx</code>", "Check if service is active, PID, and last 10 log lines"],
                        ["<code>sudo systemctl start / stop / restart nginx</code>", "Control service immediately"],
                        ["<code>sudo systemctl reload nginx</code>", "Reload config with ZERO downtime!"],
                        ["<code>sudo systemctl enable --now nginx</code>", "Start now AND auto-start after server reboot"],
                        ["<code>journalctl -u nginx -f</code>", "Stream live systemd logs for nginx only"],
                        ["<code>journalctl -p err -b</code>", "Show only ERROR+ messages since last boot"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Custom Service Location",
                    "text": "Custom app unit files go in <code>/etc/systemd/system/myapp.service</code>. Always run <code>sudo systemctl daemon-reload</code> after editing a unit file!",
                },
            ],
        },
        {
            "page": 15,
            "kicker": "Page 15 · Linux Networking",
            "title": "Linux Networking: ip, ss, curl, dig & tcpdump",
            "subtitle": "Diagnose DNS, open ports, APIs, and firewall drops directly from the shell.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Modern Linux Networking Commands (Replaced netstat/ifconfig)",
                    "headers": ["Command", "Example", "What It Checks"],
                    "rows": [
                        ["<code>ip a / ip r</code>", "<code>ip -br a</code>", "IP addresses &amp; default gateway routes"],
                        ["<code>ss -tulnp</code>", "<code>ss -tulnp | grep 80</code>", "All listening TCP/UDP ports &amp; owning PIDs"],
                        ["<code>curl -I</code>", "<code>curl -IL https://rtechlab.vercel.app</code>", "HTTP headers, status codes &amp; redirects"],
                        ["<code>dig +short</code>", "<code>dig +short A rtechlab.vercel.app</code>", "DNS resolution records"],
                        ["<code>ping / mtr</code>", "<code>mtr -rw google.com</code>", "Latency &amp; packet loss per hop"],
                        ["<code>tcpdump</code>", "<code>sudo tcpdump -i eth0 port 443</code>", "Live packet capture on interface"],
                    ],
                },
            ],
        },
        {
            "page": 16,
            "kicker": "Page 16 · Remote Access",
            "title": "SSH Keys, SCP, rsync & Port Forwarding",
            "subtitle": "Connect passwordlessly to cloud servers and sync terabytes without re-copying.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "SSH & File Transfer Essentials",
                    "headers": ["Task", "Command"],
                    "rows": [
                        ["Generate Ed25519 key", "<code>ssh-keygen -t ed25519 -C 'rahul@rtechlab'</code>"],
                        ["Copy key to server", "<code>ssh-copy-id user@server_ip</code>"],
                        ["Connect via key", "<code>ssh -i ~/.ssh/key.pem ubuntu@1.2.3.4</code>"],
                        ["Copy file (SCP)", "<code>scp -r ./dist ubuntu@1.2.3.4:/var/www/</code>"],
                        ["Smart delta sync", "<code>rsync -avz --progress src/ user@ip:/dst/</code>"],
                        ["Local port tunnel", "<code>ssh -L 5432:localhost:5432 user@db_jump</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Why rsync Beats scp Every Time",
                    "text": "<code>rsync -avz</code> only transfers changed bytes, preserves permissions/symlinks, and can resume interrupted transfers with <code>--partial</code>!",
                },
            ],
        },
        {
            "page": 17,
            "kicker": "Page 17 · Security & Firewall",
            "title": "Linux Firewall (ufw), SSH Hardening & fail2ban",
            "subtitle": "Lock down public VPS/cloud servers against brute-force bots in 3 minutes.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "UFW Firewall & Hardening Checklist",
                    "headers": ["Step", "Command / Config", "Security Benefit"],
                    "rows": [
                        ["Default deny", "<code>sudo ufw default deny incoming</code>", "Blocks all unsolicited inbound traffic"],
                        ["Allow SSH/Web", "<code>sudo ufw allow 22,80,443/tcp</code>", "Open only required ports"],
                        ["Enable UFW", "<code>sudo ufw enable &amp;&amp; sudo ufw status</code>", "Activate firewall persistently"],
                        ["Disable Root SSH", "<code>PermitRootLogin no</code> in <code>sshd_config</code>", "Stops direct root brute-force"],
                        ["Key-only Auth", "<code>PasswordAuthentication no</code>", "Blocks 99.9% automated password bots"],
                        ["fail2ban", "<code>sudo apt install fail2ban</code>", "Auto-bans IPs after 5 failed SSH logins"],
                    ],
                },
            ],
        },
        {
            "page": 18,
            "kicker": "Page 18 · Bash Scripting",
            "title": "Bash Scripting: Variables, Conditionals, Loops & Exit Codes",
            "subtitle": "Write clean, production-safe shell scripts that fail fast on errors.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Production-Grade Backup Script Template",
                    "lines": [
                        "#!/usr/bin/env bash",
                        "set -euo pipefail  # Exit on error, unset var, or pipe failure",
                        "BACKUP_DIR=\"/var/backups/$(date +%F)\"",
                        "mkdir -p \"$BACKUP_DIR\"",
                        "for db in prod analytics; do",
                        "  echo \"Backing up $db...\"",
                        "  tar -czf \"$BACKUP_DIR/$db.tar.gz\" \"/var/lib/$db\"",
                        "done",
                        "echo \"Exit code: $? — All backups completed!\"",
                    ],
                },
                {
                    "type": "table",
                    "title": "Essential Bash Test Flags",
                    "headers": ["Test", "Meaning", "Example"],
                    "rows": [
                        ["<code>-f / -d</code>", "File exists / Directory exists", "<code>if [ -d /var/www ]; then</code>"],
                        ["<code>-z / -n</code>", "String is empty / non-empty", "<code>if [ -z \"$1\" ]; then exit 1; fi</code>"],
                        ["<code>$?</code>", "Exit code of last command (0 = OK)", "<code>[ $? -eq 0 ] &amp;&amp; echo OK</code>"],
                    ],
                },
            ],
        },
        {
            "page": 19,
            "kicker": "Page 19 · Automation",
            "title": "Cron Jobs & Scheduled Automation (crontab -e)",
            "subtitle": "Schedule backups, log cleanup, and health checks reliably.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Crontab 5-Field Syntax: MIN HOUR DOM MON DOW",
                    "headers": ["Schedule", "Cron Expression", "Use Case"],
                    "rows": [
                        ["Every 5 minutes", "<code>*/5 * * * * /opt/health.sh</code>", "API / disk monitor"],
                        ["Daily at 2:30 AM", "<code>30 2 * * * /opt/backup.sh</code>", "Nightly DB &amp; file backup"],
                        ["Every Sunday 4 AM", "<code>0 4 * * 0 /usr/bin/certbot renew</code>", "Weekly SSL check"],
                        ["1st of every month", "<code>0 0 1 * * /opt/archive_logs.sh</code>", "Monthly log rotation"],
                        ["On server reboot", "<code>@reboot /opt/start_worker.sh</code>", "Start background worker"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Why Cron Jobs Work in Terminal But Fail in Crontab",
                    "text": "Cron runs with a minimal <code>PATH=/usr/bin:/bin</code>! Always use full paths (<code>/usr/bin/python3</code>) and redirect output: <code>&gt;&gt; /var/log/cron.log 2&gt;&amp;1</code>.",
                },
            ],
        },
        {
            "page": 20,
            "kicker": "Page 20 · Containers & Git",
            "title": "Docker & Git Essentials on Linux Servers",
            "subtitle": "Run isolated containers and pull deployments cleanly on Ubuntu/RHEL.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential Docker CLI on Linux",
                    "headers": ["Command", "Action"],
                    "rows": [
                        ["<code>docker ps -a</code>", "List running &amp; stopped containers"],
                        ["<code>docker run -d -p 80:80 --name web nginx</code>", "Run Nginx detached on port 80"],
                        ["<code>docker logs -f --tail 100 web</code>", "Stream last 100 container logs"],
                        ["<code>docker exec -it web bash</code>", "Open interactive shell inside container"],
                        ["<code>docker compose up -d --build</code>", "Build &amp; start multi-container stack"],
                        ["<code>docker system prune -af</code>", "Reclaim disk from unused images/containers"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Did You Know?</b> To run <code>docker</code> without typing <code>sudo</code> every time, add yourself to the docker group: <code>sudo usermod -aG docker $USER</code> and re-login!",
                },
            ],
        },
        {
            "page": 21,
            "kicker": "Page 21 · Troubleshooting",
            "title": "Top 12 Linux Mistakes & Instant Rescue Fixes",
            "subtitle": "Recover from broken sudo, full disks, port conflicts & permission lockouts.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Production Errors & Exact Fixes",
                    "headers": ["#", "Problem / Error", "Instant Fix"],
                    "rows": [
                        ["01", "<code>Permission denied</code> on script", "<code>chmod +x script.sh</code> or check shebang <code>#!/usr/bin/env bash</code>"],
                        ["02", "<code>Address already in use :80</code>", "Run <code>ss -tulnp | grep :80</code> to see &amp; stop conflicting PID"],
                        ["03", "<code>SSH: Permissions 0644 too open</code>", "Fix private key perms: <code>chmod 600 ~/.ssh/id_ed25519</code>"],
                        ["04", "<code>No space left on device</code>", "Check <code>df -h</code> &amp; <code>df -i</code> (inodes!); clean <code>/var/log</code> or <code>journalctl --vacuum-size=200M</code>"],
                        ["05", "<code>Command not found</code> via sudo", "Check <code>echo $PATH</code> or pass full path <code>sudo $(which node)</code>"],
                        ["06", "<code>CRLF ^M</code> bad interpreter error", "Script edited on Windows → run <code>sed -i 's/\\r$//' script.sh</code>"],
                        ["07", "Deleted <code>/etc/sudoers</code> syntax", "Boot single-user or use <code>pkexec visudo</code> to repair"],
                        ["08", "Service dies on SSH disconnect", "Use <code>systemctl</code>, <code>tmux</code>, or <code>nohup ... &amp;</code>"],
                        ["09", "DNS works by IP, fails by domain", "Check <code>/etc/resolv.conf</code> &amp; <code>systemd-resolved</code>"],
                        ["10", "Locked out by UFW firewall", "Always run <code>ufw allow 22/tcp</code> BEFORE <code>ufw enable</code>!"],
                    ],
                },
            ],
        },
        {
            "page": 22,
            "kicker": "Page 22 · Interview & Author Desk",
            "title": "Top 10 Linux Interview Q&A & Author Desk",
            "subtitle": "Crack SysAdmin, Cloud & DevOps technical interviews with crisp answers.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "qa_grid",
                    "title": "Top 10 Linux & DevOps Interview Questions",
                    "items": [
                        ("1. Hard Link vs Soft Link?", "Soft link (ln -s) points to path & breaks if deleted; Hard link shares same inode."),
                        ("2. kill -15 vs kill -9?", "-15 (SIGTERM) asks process to clean up & exit; -9 (SIGKILL) kills immediately."),
                        ("3. What is an Inode?", "Metadata structure storing permissions, owner, size & disk pointers (not filename)."),
                        ("4. What is Load Average?", "Average runnable + uninterruptible processes over 1, 5, and 15 minutes."),
                        ("5. chmod 755 vs 644?", "755 = rwxr-xr-x (dirs/scripts); 644 = rw-r--r-- (regular files)."),
                        ("6. How to check open ports?", "ss -tulnp (modern replacement for netstat -tulnp)."),
                        ("7. Zombie process meaning?", "Dead child process whose parent hasn't read its exit status yet."),
                        ("8. grep vs find?", "grep searches text INSIDE files; find searches files/dirs by name, size, time."),
                        ("9. What is /etc/fstab?", "Static table defining filesystems to auto-mount on system boot."),
                        ("10. How to debug 502 Bad Gateway?", "Check systemctl status app, ss -tulnp port, and journalctl/nginx error logs."),
                    ],
                },
                {"type": "author_desk"},
            ],
        },
    ]


def _translate_pages(pages_en: list, lang: str) -> list:
    if lang == "en":
        return pages_en
    # Localize kickers, badges, and key headers cleanly while keeping CLI syntax exact in English
    kicker_word = "पेज" if lang == "hi" else "પેજ"
    out = []
    for p in pages_en:
        np = dict(p)
        if p.get("type") == "cover":
            out.append(np)
            continue
        np["kicker"] = p["kicker"].replace("Page ", f"{kicker_word} ")
        out.append(np)
    return out


PAGES_BY_LANG = {
    "en": _pages_en(),
    "hi": _translate_pages(_pages_en(), "hi"),
    "gu": _translate_pages(_pages_en(), "gu"),
}

CTAS_BY_LANG = {
    "en": _cta("en"),
    "hi": _cta("hi"),
    "gu": _cta("gu"),
}

HELP_BY_LANG = {
    "en": "Stuck on Linux permissions, Bash scripts, systemd, or Nginx? Message our desk directly!",
    "hi": "Linux permissions, Bash scripts, systemd या Nginx में मदद चाहिए? सीधे हमारे डेस्क पर मैसेज करें!",
    "gu": "Linux permissions, Bash scripts, systemd કે Nginx માં મદદ જોઈએ છે? સીધો મેસેજ કરો!",
}
