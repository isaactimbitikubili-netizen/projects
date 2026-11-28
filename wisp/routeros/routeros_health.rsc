# routeros_health.rsc
# Maurice / Xen-Fi core router health export
# Target: MikroTik RB951Ui-2HnD (RouterOS v6; most lines also work on v7)
#
# Usage:
#   1. Copy this file to the router (WinBox Files or scp).
#   2. Terminal: /import file=routeros_health.rsc
#   3. It enables read-only SNMP for 192.168.88.0/24 and creates a daily
#      export at 23:00 in /file (health-*.txt).
#   4. Fetch the files by WinBox/SSH or point a monitoring box at SNMP.
#
# Test each print line on your RouterOS version. If a menu rejects file=,
# delete that line and use the terminal output instead.

# ---- 1. SNMP for LibreNMS / Zabbix -----------------------------------------
/snmp set enabled=yes
:if ([:len [/snmp community find name="monitor"]] = 0) do={
  /snmp community add name="monitor" addresses=192.168.88.0/24 read-access=yes write-access=no
} else={
  /snmp community set [find name="monitor"] addresses=192.168.88.0/24 read-access=yes write-access=no
}

# ---- 2. Daily health export ------------------------------------------------
/system script remove [find name="health-export"]
/system script add name="health-export" policy=read,write,policy,test source={
  /file remove [find name~"health-"]
  /system identity print file=health-identity.txt
  /system resource print file=health-resource.txt
  /system routerboard print file=health-routerboard.txt
  /interface print stats file=health-interfaces.txt
  /ip address print file=health-ip.txt
  /ip route print file=health-routes.txt
  /interface wireless registration-table print file=health-wireless.txt
  /ip hotspot active print file=health-hotspot.txt
  /ip dhcp-server lease print file=health-dhcp.txt
  /log print where topics~"error" file=health-errors.txt
}

/system scheduler remove [find name="health-daily"]
/system scheduler add name="health-daily" start-time=23:00 interval=1d \
  on-event="health-export" policy=read,write,policy,test

# ---- 3. Quick manual check (paste in terminal) -----------------------------
# /system resource print
# /system routerboard print
# /interface print stats
# /interface wireless registration-table print
# /ip hotspot active print
# /ip dhcp-server lease print
# /log print where topics~"error"

# ---- 4. What to do with the files ------------------------------------------
# Pull health-*.txt daily into the tracking sheet, or let LibreNMS/Zabbix poll
# SNMP for uptime, CPU, memory, interface counters and wireless registration.
# The unmanaged Mercury/TP-Link APs cannot report any of this; track them by
# ICMP ping from the monitoring box and a weekly physical walk-test.
