#!/usr/bin/env python3
"""
22-Page Dual-Style Data for Cisco CCNA 200-301 & Networking (English, Hindi, Gujarati).
"""


def _cta(lang: str) -> dict:
    if lang == "hi":
        return {
            "type": "free_cta",
            "badge": "5-पेज फ्री प्रिव्यू पूरा हुआ",
            "headline": "पेज 1–5 पसंद आए? सिर्फ ₹22 में सभी 22 पेजेस अनलॉक करें!",
            "sub": "पेज 6–22 तुरंत पाएं: IPv4 सबनेटिंग (/24–/30), VLAN व Trunking, STP, OSPF, NAT/PAT, ACLs, Cisco IOS कमांड्स व टॉप 10 CCNA इंटरव्यू Q&A।",
            "btn_text": "पूरे 22 पेजेस अनलॉक करें — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=ccna&plan=cheatsheet&lang=hi",
        }
    if lang == "gu":
        return {
            "type": "free_cta",
            "badge": "5-પેજ ફ્રી પ્રિવ્યુ પૂર્ણ",
            "headline": "પેજ 1–5 ગમ્યા? માત્ર ₹22 માં બધા 22 પેજ અનલોક કરો!",
            "sub": "પેજ 6–22 તરત મેળવો: IPv4 સબનેટિંગ (/24–/30), VLAN અને Trunking, STP, OSPF, NAT/PAT, ACLs, Cisco IOS કમાન્ડ્સ અને ટોપ 10 CCNA ઇન્ટરવ્યુ Q&A.",
            "btn_text": "બધા 22 પેજ અનલોક કરો — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=ccna&plan=cheatsheet&lang=gu",
        }
    return {
        "type": "free_cta",
        "badge": "5-PAGE FREE PREVIEW COMPLETE",
        "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
        "sub": "Get Pages 6–22 instantly: IPv4 Subnetting (/24–/30), VLANs & 802.1Q Trunks, STP, OSPF, NAT/PAT, ACLs, Cisco IOS CLI & Top 10 CCNA Interview Q&A.",
        "btn_text": "Unlock Full 22 Pages — ₹22 →",
        "url": "https://rtechlab.vercel.app/notes?book=ccna&plan=cheatsheet",
    }


def _pages_en() -> list:
    return [
        {"page": 1, "type": "cover", "title": "Cisco CCNA 200-301 & Networking"},
        {
            "page": 2,
            "kicker": "Page 02 · Complete Syllabus",
            "title": "Full 22-Page Index & CCNA 200-301 Roadmap",
            "subtitle": "22 Pages · ₹1 Per Page · Everything Needed for CCNA 200-301 & Network Engineer Roles",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Part 1: OSI, Subnetting & Switching (Pages 1–11)",
                    "left_headers": ["Page", "Topic Covered"],
                    "left_rows": [
                        ["01", "<b>Official Cover</b> — CCNA 200-301 Edition"],
                        ["02", "<b>Full 22-Page Index</b> & Network Career Map"],
                        ["03", "<b>7-Layer OSI Model</b> vs 4-Layer TCP/IP"],
                        ["04", "<b>Cables, Duplex & Topology:</b> Cat6, Fiber, SFP"],
                        ["05", "<b>IPv4 Classes & Private IPs</b> (Free Finale)"],
                        ["06", "<b>CIDR Subnetting Cheat Sheet</b> (/24 to /30)"],
                        ["07", "<b>IPv6 Addressing:</b> Global, Link-Local & EUI-64"],
                        ["08", "<b>ARP, ICMP, DHCP (DORA)</b> & DNS Flow"],
                        ["09", "<b>Switching & MAC Table</b> Learning/Flooding"],
                        ["10", "<b>VLANs, 802.1Q Trunking</b> & Router-on-a-Stick"],
                        ["11", "<b>Spanning Tree (STP / RSTP)</b> Root Bridge Rules"],
                    ],
                    "right_title": "Part 2: Routing, Security & IOS CLI (Pages 12–22)",
                    "right_headers": ["Page", "Topic Covered"],
                    "right_rows": [
                        ["12", "<b>Static Routing & AD Values</b> (Connected=0, OSPF=110)"],
                        ["13", "<b>OSPF Single-Area:</b> DR/BDR, Hello/Dead & Cost"],
                        ["14", "<b>EtherChannel (LACP/PAgP)</b> & FHRP (HSRP/VRRP)"],
                        ["15", "<b>NAT, PAT (Overload)</b> & Port Forwarding"],
                        ["16", "<b>Standard vs Extended ACLs</b> & Wildcard Masks"],
                        ["17", "<b>Wireless LANs (WLC/CAPWAP)</b> & Port Security"],
                        ["18", "<b>Network Automation:</b> SDN, REST APIs, JSON, Ansible"],
                        ["19", "<b>Essential Cisco IOS CLI</b> (show & debug commands)"],
                        ["20", "<b>Syslog, SNMP, NTP & SSH</b> Device Hardening"],
                        ["21", "<b>Top 12 CCNA Mistakes</b> & Packet Tracer Fixes"],
                        ["22", "<b>Top 10 CCNA Interview Q&A</b> + Author & QR Desk"],
                    ],
                },
                {
                    "type": "flow",
                    "title": "4-Stage CCNA 200-301 Mastery Path",
                    "steps": [
                        ("1. Fundamentals", "OSI, TCP/IP & IPv4"),
                        ("2. Switching", "VLANs, Trunks & STP"),
                        ("3. Routing", "Static, OSPF & NAT"),
                        ("4. Security & Auto", "ACLs, SSH & REST"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Career Roles Unlocked After Mastering These 22 Pages",
                    "headers": ["Job Role", "Daily Networking Skills Used", "Avg. Starting CTC (India)"],
                    "rows": [
                        ["<b>NOC / Network Support Eng</b>", "VLANs, Ping/Traceroute, Switchports, SNMP", "₹3.0 – ₹5.5 LPA"],
                        ["<b>Junior Network Engineer</b>", "OSPF, NAT/PAT, ACLs, Cisco IOS, Firewall", "₹4.0 – ₹7.5 LPA"],
                        ["<b>Cloud Network Specialist</b>", "VPC Subnets, CIDR, BGP/VPN, Load Balancers", "₹5.5 – ₹11.0 LPA"],
                    ],
                },
            ],
        },
        {
            "page": 3,
            "kicker": "Page 03 · Reference Models",
            "title": "7-Layer OSI Model vs 4-Layer TCP/IP Suite",
            "subtitle": "Memorize PDU names, protocols, and devices at every layer in 60 seconds.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "OSI 7 Layers — Protocols, PDUs & Hardware Devices",
                    "headers": ["Layer", "Name", "PDU", "Key Protocols / Devices"],
                    "rows": [
                        ["<b>L7</b>", "Application", "Data", "HTTP, HTTPS, DNS, DHCP, SSH, SNMP"],
                        ["<b>L6</b>", "Presentation", "Data", "TLS/SSL Encryption, JPEG, UTF-8, ASCII"],
                        ["<b>L5</b>", "Session", "Data", "NetBIOS, RPC, Session Sync &amp; Teardown"],
                        ["<b>L4</b>", "Transport", "Segment", "TCP (Reliable) &amp; UDP (Fast) · Port Numbers"],
                        ["<b>L3</b>", "Network", "Packet", "IPv4/IPv6, ICMP, OSPF · <b>Routers &amp; L3 Switches</b>"],
                        ["<b>L2</b>", "Data Link", "Frame", "Ethernet MAC, 802.1Q VLAN, STP · <b>Switches</b>"],
                        ["<b>L1</b>", "Physical", "Bits", "Cat6, Fiber Optics, SFP, Hubs, RJ-45"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Mnemonic: 'Please Do Not Throw Sausage Pizza Away'",
                    "text": "<b>P</b>hysical (1) → <b>D</b>ata Link (2) → <b>N</b>etwork (3) → <b>T</b>ransport (4) → <b>S</b>ession (5) → <b>P</b>resentation (6) → <b>A</b>pplication (7).",
                },
            ],
        },
        {
            "page": 4,
            "kicker": "Page 04 · Physical Media",
            "title": "Ethernet Cables, Duplex & Fiber Optics (SFP)",
            "subtitle": "Choose the right cable, connector, and speed standard for LAN and Data Center uplinks.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Copper & Fiber Standards Compared",
                    "headers": ["Media", "Max Speed", "Max Distance", "Use Case"],
                    "rows": [
                        ["<b>Cat5e</b>", "1 Gbps", "100 meters", "Legacy office PCs &amp; IP phones"],
                        ["<b>Cat6 / Cat6a</b>", "10 Gbps", "55m (Cat6) / 100m (6a)", "Modern office &amp; Wi-Fi 6 AP uplinks"],
                        ["<b>MMF (OM3/OM4)</b>", "10–100 Gbps", "300–550 meters", "Building / Rack-to-Rack switch uplinks"],
                        ["<b>SMF (OS2)</b>", "100+ Gbps", "10–80+ km", "Campus, ISP &amp; Metro backbone links"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Straight-Through vs Crossover (Auto-MDIX)",
                    "text": "T568B Straight-Through connects <b>Unlike devices</b> (PC ↔ Switch, Switch ↔ Router). Modern switches support <b>Auto-MDIX</b> so any cable works automatically!",
                },
            ],
        },
        {
            "page": 5,
            "kicker": "Page 05 · IPv4 Basics (Free Finale)",
            "title": "IPv4 Classes, Private IPs (RFC 1918) & Reserved",
            "subtitle": "Identify Public vs Private IPs and special loopback/APIPA ranges instantly.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "IPv4 Address Classes & RFC 1918 Private Ranges",
                    "headers": ["Class / Type", "1st Octet / Range", "Default Mask", "Notes"],
                    "rows": [
                        ["<b>Class A</b>", "<code>1 – 126</code> (Private: <code>10.0.0.0/8</code>)", "<code>255.0.0.0</code> (/8)", "16.7M hosts per net (Large Enterprise)"],
                        ["<b>Loopback</b>", "<code>127.0.0.0/8</code> (<code>127.0.0.1</code>)", "Reserved", "Localhost self-testing (TCP/IP stack)"],
                        ["<b>Class B</b>", "<code>128 – 191</code> (Private: <code>172.16–31.x.x</code>)", "<code>255.255.0.0</code> (/16)", "65,534 hosts per net"],
                        ["<b>APIPA</b>", "<code>169.254.0.0/16</code>", "Auto-assigned", "Windows/Mac self-IP when DHCP fails!"],
                        ["<b>Class C</b>", "<code>192 – 223</code> (Private: <code>192.168.0.0/16</code>)", "<code>255.255.255.0</code> (/24)", "254 usable hosts (Home &amp; Office LAN)"],
                    ],
                },
                {"type": "free_cta"},
            ],
        },
        {
            "page": 6,
            "kicker": "Page 06 · Subnetting Mastery",
            "title": "CIDR Subnetting Cheat Sheet (/24 to /30)",
            "subtitle": "Calculate Network ID, Broadcast, Usable Hosts & Wildcard Mask in 5 seconds.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "The CCNA Exam Magic Subnetting Table",
                    "headers": ["CIDR", "Subnet Mask", "Block Size", "Usable Hosts (2^h - 2)", "Wildcard Mask"],
                    "rows": [
                        ["<code>/24</code>", "<code>255.255.255.0</code>", "256", "<b>254</b>", "<code>0.0.0.255</code>"],
                        ["<code>/25</code>", "<code>255.255.255.128</code>", "128", "<b>126</b>", "<code>0.0.0.127</code>"],
                        ["<code>/26</code>", "<code>255.255.255.192</code>", "64", "<b>62</b>", "<code>0.0.0.63</code>"],
                        ["<code>/27</code>", "<code>255.255.255.224</code>", "32", "<b>30</b>", "<code>0.0.0.31</code>"],
                        ["<code>/28</code>", "<code>255.255.255.240</code>", "16", "<b>14</b>", "<code>0.0.0.15</code>"],
                        ["<code>/29</code>", "<code>255.255.255.248</code>", "8", "<b>6</b>", "<code>0.0.0.7</code>"],
                        ["<code>/30</code>", "<code>255.255.255.252</code>", "4", "<b>2</b> (Point-to-Point)", "<code>0.0.0.3</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "5-Second Subnetting Formula",
                    "text": "<b>Block Size</b> = <code>256 - Interesting Octet</code>. Example: <code>/26</code> → 256 - 192 = <b>64</b>. Subnets: <code>.0, .64, .128, .192</code>. Broadcast = next subnet minus 1!",
                },
            ],
        },
        {
            "page": 7,
            "kicker": "Page 07 · IPv6",
            "title": "IPv6 Addressing: Types, Compression & EUI-64",
            "subtitle": "Master 128-bit hexadecimal IPv6 addresses without breaking a sweat.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "IPv6 Address Types & Prefixes",
                    "headers": ["Type", "Prefix", "IPv4 Equivalent", "Purpose"],
                    "rows": [
                        ["<b>Global Unicast (GUA)</b>", "<code>2000::/3</code> (usually <code>2001:...</code>)", "Public IPv4", "Internet-routable address"],
                        ["<b>Unique Local (ULA)</b>", "<code>FC00::/7</code> (<code>FD00::/8</code>)", "Private RFC 1918", "Internal corporate routing"],
                        ["<b>Link-Local (LLA)</b>", "<code>FE80::/10</code>", "APIPA (better!)", "Auto-created on every interface for local LAN"],
                        ["<b>Loopback / Unspecified</b>", "<code>::1/128</code> · <code>::/128</code>", "127.0.0.1 / 0.0.0.0", "Self-test / Default route <code>::/0</code>"],
                        ["<b>Multicast</b>", "<code>FF00::/8</code>", "224.0.0.0/4", "Replaces Broadcast! (<code>FF02::1</code> = All Nodes)"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Did You Know?</b> IPv6 has <b>NO Broadcast</b>! Neighbor Discovery (NDP) uses Multicast instead of ARP broadcasts.",
                },
            ],
        },
        {
            "page": 8,
            "kicker": "Page 08 · Core Services",
            "title": "ARP, ICMP, DHCP (DORA) & DNS Resolution",
            "subtitle": "Trace every packet from plugging in an Ethernet cable to loading google.com.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "flow",
                    "title": "DHCP 4-Step DORA Process (UDP Ports 67 & 68)",
                    "steps": [
                        ("1. Discover", "Client Broadcasts"),
                        ("2. Offer", "Server Offers IP"),
                        ("3. Request", "Client Accepts IP"),
                        ("4. Ack", "Lease Confirmed"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Essential L2/L3 Helper Protocols",
                    "headers": ["Protocol", "Function", "Key Fact"],
                    "rows": [
                        ["<b>ARP</b>", "Resolves known IPv4 → unknown MAC address", "Uses L2 Broadcast (<code>FF:FF:FF:FF:FF:FF</code>)"],
                        ["<b>ICMP</b>", "<code>ping</code> &amp; <code>traceroute</code> diagnostics", "Echo Request (Type 8) / Echo Reply (Type 0)"],
                        ["<b>DNS (Port 53)</b>", "Resolves domain name → IP address", "UDP 53 for queries; TCP 53 for zone transfers"],
                        ["<b>DHCP Relay</b>", "Forwards DHCP broadcasts across Router", "<code>ip helper-address &lt;DHCP_IP&gt;</code> on Router subif"],
                    ],
                },
            ],
        },
        {
            "page": 9,
            "kicker": "Page 09 · Layer 2 Switching",
            "title": "Ethernet Switching & MAC Address Table Logic",
            "subtitle": "How a Cisco Catalyst switch learns, forwards, filters, and floods frames.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "3 Core Switch Operations",
                    "headers": ["Action", "When It Happens", "Target Port"],
                    "rows": [
                        ["<b>Learn</b>", "Every incoming frame's <b>Source MAC</b>", "Added to CAM/MAC table for 300s"],
                        ["<b>Forward</b>", "Destination MAC IS in MAC table", "Sent ONLY out that single port (Unicast)"],
                        ["<b>Flood</b>", "Destination MAC is Unknown, Broadcast, or Multicast", "Sent out ALL ports in same VLAN except incoming port"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Collision Domain vs Broadcast Domain",
                    "text": "Every Switch port is its own <b>Collision Domain</b> (Full Duplex = 0 collisions). Every Switch port is in the SAME <b>Broadcast Domain</b> unless separated by VLANs or a Router!",
                },
            ],
        },
        {
            "page": 10,
            "kicker": "Page 10 · VLANs & Trunking",
            "title": "VLANs, 802.1Q Trunking & Router-on-a-Stick",
            "subtitle": "Segment departments logically and route between VLANs using subinterfaces.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Cisco IOS: Access Port, 802.1Q Trunk & ROAS Config",
                    "lines": [
                        "! Switch Access Port (VLAN 10)",
                        "Switch(config)# vlan 10",
                        "Switch(config-vlan)# name SALES",
                        "Switch(config)# int g0/1",
                        "Switch(config-if)# switchport mode access",
                        "Switch(config-if)# switchport access vlan 10",
                        "! Switch Trunk Port + Router-on-a-Stick",
                        "Switch(config-if)# switchport mode trunk",
                        "Router(config)# int g0/0.10",
                        "Router(config-subif)# encapsulation dot1Q 10",
                        "Router(config-subif)# ip address 192.168.10.1 255.255.255.0",
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Native VLAN Mismatch Warning!",
                    "text": "802.1Q leaves the <b>Native VLAN</b> (default VLAN 1) untagged. Both ends of a trunk MUST have the exact same Native VLAN (best practice: change to unused VLAN 999).",
                },
            ],
        },
        {
            "page": 11,
            "kicker": "Page 11 · Spanning Tree",
            "title": "Spanning Tree Protocol (STP / RSTP) Loop Prevention",
            "subtitle": "Stop broadcast storms by electing Root Bridge, Root Ports & Designated Ports.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "STP Root Bridge & Port Role Election Rules",
                    "headers": ["Step", "Rule", "Winner"],
                    "rows": [
                        ["<b>1. Root Bridge</b>", "Lowest Bridge ID (Priority + MAC)", "Default Priority = 32768 (Lowest wins!)"],
                        ["<b>2. Root Port (RP)</b>", "1 per Non-Root Switch", "Lowest Root Path Cost → Lowest Neighbor BID"],
                        ["<b>3. Designated Port (DP)</b>", "1 per network segment", "All ports on Root Bridge are Designated!"],
                        ["<b>4. Blocked Port</b>", "Remaining redundant links", "Discards data frames to prevent L2 loops"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Did You Know?</b> Enable <code>spanning-tree portfast</code> + <code>bpduguard enable</code> on access ports connected to PCs so they jump straight to Forwarding in 0 seconds!",
                },
            ],
        },
        {
            "page": 12,
            "kicker": "Page 12 · Routing Core",
            "title": "Static Routing, Default Routes & Administrative Distance",
            "subtitle": "Understand how routers pick the best path when multiple routing sources exist.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Administrative Distance (AD) Table — Lower = More Trusted",
                    "headers": ["Route Source", "AD Value", "Cisco IOS Command / Example"],
                    "rows": [
                        ["<b>Connected</b>", "<code>0</code>", "Directly attached interface"],
                        ["<b>Static Route</b>", "<code>1</code>", "<code>ip route 10.2.0.0 255.255.0.0 192.168.1.2</code>"],
                        ["<b>eBGP</b>", "<code>20</code>", "External ISP / Internet routing"],
                        ["<b>EIGRP</b>", "<code>90</code>", "Cisco Hybrid IGP"],
                        ["<b>OSPF</b>", "<code>110</code>", "Open Standard Link-State IGP"],
                        ["<b>RIP</b>", "<code>120</code>", "Legacy Distance-Vector (Hop count max 15)"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Longest Prefix Match Always Wins First!",
                    "text": "Before checking AD, a router ALWAYS picks the <b>most specific prefix</b> (e.g., <code>/26</code> beats <code>/24</code>, and <code>/24</code> beats default route <code>0.0.0.0/0</code>)!",
                },
            ],
        },
        {
            "page": 13,
            "kicker": "Page 13 · Dynamic Routing",
            "title": "OSPF Single-Area (Area 0) Configuration & States",
            "subtitle": "Build OSPF neighbor adjacencies and calculate Cost = 100 Mbps / Bandwidth.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Cisco IOS OSPF Area 0 Config & Verification",
                    "lines": [
                        "Router(config)# router ospf 1",
                        "Router(config-router)# router-id 1.1.1.1",
                        "Router(config-router)# network 192.168.10.0 0.0.0.255 area 0",
                        "Router(config-router)# passive-interface g0/1  ! LAN facing",
                        "Router# show ip ospf neighbor   ! Verify FULL state",
                        "Router# show ip route ospf      ! Verify O routes",
                    ],
                },
                {
                    "type": "table",
                    "title": "OSPF Neighbor Requirements (Must Match!)",
                    "headers": ["Parameter", "Default Value", "Result if Mismatched"],
                    "rows": [
                        ["<b>Area ID</b>", "Area 0 (Backbone)", "Stuck / No neighbor adjacency"],
                        ["<b>Hello / Dead Timers</b>", "10s / 40s (Broadcast)", "Adjacency drops"],
                        ["<b>Subnet Mask &amp; MTU</b>", "Exact match required", "Stuck in EXSTART/EXCHANGE"],
                    ],
                },
            ],
        },
        {
            "page": 14,
            "kicker": "Page 14 · Redundancy",
            "title": "EtherChannel (LACP) & First Hop Redundancy (HSRP)",
            "subtitle": "Bundle physical links for 2x–8x bandwidth and eliminate single-gateway failures.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "EtherChannel Modes (LACP 802.3ad vs PAgP)",
                    "headers": ["Protocol", "Side A", "Side B", "Forms Channel?"],
                    "rows": [
                        ["<b>LACP (Standard)</b>", "Active", "Active / Passive", "✅ Yes"],
                        ["<b>LACP (Standard)</b>", "Passive", "Passive", "❌ No (Both waiting!)"],
                        ["<b>PAgP (Cisco)</b>", "Desirable", "Desirable / Auto", "✅ Yes"],
                        ["<b>Static</b>", "On", "On", "✅ Yes (No negotiation)"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "HSRP Virtual Gateway (Cisco Proprietary)",
                    "text": "Two routers share 1 Virtual IP (e.g., <code>192.168.1.1</code>). Highest Priority (default 100) becomes <b>Active</b>; backup stays <b>Standby</b> and takes over in seconds if Active fails!",
                },
            ],
        },
        {
            "page": 15,
            "kicker": "Page 15 · NAT & PAT",
            "title": "NAT, PAT (Overload) & Port Forwarding",
            "subtitle": "Translate thousands of RFC 1918 private IPs onto 1 public ISP IP address.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "3 Types of Network Address Translation",
                    "headers": ["Type", "Mapping", "Real Use Case"],
                    "rows": [
                        ["<b>Static NAT</b>", "1 Private IP ↔ 1 Public IP", "Public Web/Mail servers in DMZ"],
                        ["<b>Dynamic NAT</b>", "Many Private → Pool of Public IPs", "Limited public IP pool (1-to-1 active)"],
                        ["<b>PAT (Overload)</b>", "All Private IPs → 1 Public IP + Port#", "Home Wi-Fi &amp; 99% of corporate offices!"],
                    ],
                },
                {
                    "type": "code_block",
                    "title": "Cisco IOS PAT (Overload) Configuration",
                    "lines": [
                        "Router(config)# access-list 1 permit 192.168.1.0 0.0.0.255",
                        "Router(config)# ip nat inside source list 1 interface g0/0 overload",
                        "Router(config)# int g0/1 -> ip nat inside",
                        "Router(config)# int g0/0 -> ip nat outside",
                    ],
                },
            ],
        },
        {
            "page": 16,
            "kicker": "Page 16 · Access Control Lists",
            "title": "Standard vs Extended ACLs & Wildcard Masks",
            "subtitle": "Filter traffic by IP, Protocol, and Port — remember the invisible Implicit Deny!",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Standard ACL vs Extended ACL",
                    "headers": ["Feature", "Standard ACL (1–99)", "Extended ACL (100–199)"],
                    "rows": [
                        ["<b>Matches On</b>", "Source IP ONLY", "Src IP, Dst IP, Protocol (TCP/UDP), Port"],
                        ["<b>Best Placement</b>", "Closest to <b>Destination</b>", "Closest to <b>Source</b>"],
                        ["<b>Example</b>", "<code>access-list 10 deny 10.0.0.5</code>", "<code>permit tcp any host 10.1.1.10 eq 443</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Top-Down Processing & Implicit Deny Any",
                    "text": "ACLs are read top-to-bottom and stop at the FIRST match! Every ACL ends with an invisible <code>deny any</code> — so always add <code>permit any</code> if needed.",
                },
            ],
        },
        {
            "page": 17,
            "kicker": "Page 17 · Wireless & Port Security",
            "title": "Wireless LANs (WLC/CAPWAP) & Switch Port Security",
            "subtitle": "Manage enterprise APs centrally and block rogue laptops from plugging into switch ports.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Switch Port Security Violation Modes",
                    "headers": ["Mode", "Drops Unknown MAC?", "Shuts Port Down?", "Sends Syslog/Trap?"],
                    "rows": [
                        ["<b>Protect</b>", "✅ Yes", "❌ No", "❌ No"],
                        ["<b>Restrict</b>", "✅ Yes", "❌ No", "✅ Yes (Increments counter)"],
                        ["<b>Shutdown (Default)</b>", "✅ Yes", "✅ Yes (err-disabled!)", "✅ Yes"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Recovering an err-disabled Port",
                    "text": "Run <code>shutdown</code> followed by <code>no shutdown</code> on the interface after unplugging the unauthorized device!",
                },
            ],
        },
        {
            "page": 18,
            "kicker": "Page 18 · Automation & SDN",
            "title": "Network Automation: SDN, REST APIs, JSON & Ansible",
            "subtitle": "Master CCNA Domain 6 — automate 500 switches using Python, JSON & Ansible.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Automation Tools Compared (Agentless vs Agent)",
                    "headers": ["Tool", "Language / Format", "How It Connects"],
                    "rows": [
                        ["<b>Ansible</b>", "YAML Playbooks (Agentless)", "SSH / NETCONF (Push config to 100s of devices)"],
                        ["<b>Puppet / Chef</b>", "Ruby DSL (Agent-based)", "Pulls config periodically from master"],
                        ["<b>REST APIs</b>", "JSON over HTTPS", "CRUD: GET (Read), POST (Create), PUT (Replace), DELETE"],
                        ["<b>Cisco DNA Center</b>", "SDN Controller", "Separates Control Plane from Data Plane"],
                    ],
                },
            ],
        },
        {
            "page": 19,
            "kicker": "Page 19 · Cisco IOS CLI",
            "title": "Essential Cisco IOS Commands (Show & Config)",
            "subtitle": "The fastest troubleshooting commands for Packet Tracer and real Cisco hardware.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top 10 Must-Know Cisco IOS Commands",
                    "headers": ["Command", "What It Displays / Does"],
                    "rows": [
                        ["<code>show ip interface brief</code>", "Quick status (up/up vs down/down) &amp; IPs of all ports"],
                        ["<code>show running-config</code>", "Active RAM configuration"],
                        ["<code>copy running-config startup-config</code>", "Save config to NVRAM (<code>wr</code> shortcut!)"],
                        ["<code>show vlan brief</code>", "List all VLANs &amp; assigned switchports"],
                        ["<code>show interfaces trunk</code>", "Verify active trunks, allowed &amp; native VLANs"],
                        ["<code>show ip route</code>", "Full routing table (C, L, S, O, B)"],
                        ["<code>show cdp neighbors detail</code>", "Discover directly connected Cisco devices &amp; IPs"],
                        ["<code>show mac address-table</code>", "View learned MACs &amp; ports"],
                        ["<code>no ip domain-lookup</code>", "Stop router from freezing on typos!"],
                        ["<code>service password-encryption</code>", "Hide plaintext passwords in running-config"],
                    ],
                },
            ],
        },
        {
            "page": 20,
            "kicker": "Page 20 · Management & Hardening",
            "title": "Syslog, SNMP, NTP & SSH Device Hardening",
            "subtitle": "Secure VTY lines with SSHv2 and synchronize logs with NTP.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Network Management Protocols",
                    "headers": ["Protocol", "Port", "Purpose"],
                    "rows": [
                        ["<b>NTP</b>", "UDP 123", "Sync clocks across routers/switches for accurate logs"],
                        ["<b>Syslog</b>", "UDP 514", "Centralize device logs (Levels 0 Emergency → 7 Debug)"],
                        ["<b>SNMPv3</b>", "UDP 161/162", "Monitor CPU/bandwidth securely (Auth + Encryption)"],
                        ["<b>SSHv2</b>", "TCP 22", "Encrypted CLI management (<code>transport input ssh</code>)"],
                    ],
                },
            ],
        },
        {
            "page": 21,
            "kicker": "Page 21 · Troubleshooting",
            "title": "Top 12 CCNA Mistakes & Packet Tracer Fixes",
            "subtitle": "Fix down/down ports, OSPF stuck states, and failing pings in seconds.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Lab Errors & Exact Fixes",
                    "headers": ["#", "Problem", "Instant Fix"],
                    "rows": [
                        ["01", "Router port shows <code>administratively down</code>", "Run <code>no shutdown</code> on the interface!"],
                        ["02", "Forgot <code>copy run start</code> before reload", "Save config to NVRAM using <code>wr</code>"],
                        ["03", "Inter-VLAN ping fails", "Verify trunk port + <code>encapsulation dot1Q</code> + PC default gateway"],
                        ["04", "OSPF neighbors not forming", "Check subnet mask, Area ID, Hello/Dead timers &amp; passive-interface"],
                        ["05", "ACL blocks ALL traffic", "Forgot <code>permit any</code> before invisible implicit deny"],
                        ["06", "NAT not translating", "Verify <code>ip nat inside</code> and <code>ip nat outside</code> on correct ports"],
                        ["07", "SSH login fails on VTY", "Set <code>ip domain-name</code>, <code>crypto key generate rsa</code> &amp; <code>login local</code>"],
                        ["08", "Wrong Wildcard Mask in OSPF/ACL", "Subtract Subnet Mask from <code>255.255.255.255</code>"],
                    ],
                },
            ],
        },
        {
            "page": 22,
            "kicker": "Page 22 · Interview & Author Desk",
            "title": "Top 10 CCNA Interview Q&A & Author Desk",
            "subtitle": "Crack NOC, Network Support & CCNA 200-301 interviews cleanly.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "qa_grid",
                    "title": "Top 10 CCNA & Networking Interview Questions",
                    "items": [
                        ("1. Hub vs Switch vs Router?", "Hub=L1 floods all; Switch=L2 forwards by MAC; Router=L3 routes by IP."),
                        ("2. TCP vs UDP?", "TCP is connection-oriented & reliable (HTTP/SSH); UDP is fast & connectionless (DNS/VoIP)."),
                        ("3. What is ARP?", "Resolves known IPv4 address to unknown Layer 2 MAC address via broadcast."),
                        ("4. What is a VLAN?", "Logically segments a switch into separate broadcast domains for security & speed."),
                        ("5. Default AD of Static vs OSPF?", "Static = 1, OSPF = 110, Connected = 0, eBGP = 20, EIGRP = 90."),
                        ("6. What is PAT (Overload)?", "Maps many private IPs to 1 public IP using unique source TCP/UDP port numbers."),
                        ("7. Why use Spanning Tree (STP)?", "Prevents Layer 2 broadcast storms & MAC flapping on redundant switch links."),
                        ("8. Standard vs Extended ACL?", "Standard filters Source IP only (near Dst); Extended filters Src/Dst/Port (near Src)."),
                        ("9. What is 169.254.x.x (APIPA)?", "Auto-assigned IP when a client cannot reach any DHCP server."),
                        ("10. How does Traceroute work?", "Sends packets with incrementing TTL (1,2,3...) and reads ICMP Time Exceeded."),
                    ],
                },
                {"type": "author_desk"},
            ],
        },
    ]


def _translate_pages(pages_en: list, lang: str) -> list:
    if lang == "en":
        return pages_en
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
CTAS_BY_LANG = {"en": _cta("en"), "hi": _cta("hi"), "gu": _cta("gu")}
HELP_BY_LANG = {
    "en": "Stuck on Subnetting, VLANs, OSPF, or Packet Tracer labs? Message our desk directly!",
    "hi": "Subnetting, VLANs, OSPF या Packet Tracer लैब में मदद चाहिए? सीधे मैसेज करें!",
    "gu": "Subnetting, VLANs, OSPF કે Packet Tracer લેબમાં મદદ જોઈએ છે? સીધો મેસેજ કરો!",
}
