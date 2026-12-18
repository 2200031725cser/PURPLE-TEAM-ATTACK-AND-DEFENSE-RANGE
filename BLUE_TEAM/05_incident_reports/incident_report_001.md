# BLUE TEAM - SECURITY INCIDENT REPORT

## 1. Incident Information

Incident ID: BT-001
Date: 27 November 2026
Target: Alpine Linux Nginx Web Server
Target IP: 192.168.56.101
Monitoring Host: Ubuntu
Monitoring IP: 192.168.56.1
Incident Type: Suspicious Web Request Activity
Severity: Low
Classification: Controlled Lab Security Test

## 2. Incident Description

During controlled Blue Team testing, multiple requests were
sent to the web server to examine its security configuration.

Requests targeted administrative paths, backup resources,
and sensitive configuration files.

## 3. Observed Events

| Source IP | Requested Path | HTTP Status | Observation |
|---|---|---|---|
| 192.168.56.1 | /admin | 404 | Administrative path probe |
| 192.168.56.1 | /config.bak | 403 | Backup file access blocked |
| 192.168.56.1 | /backup | 404 | Backup directory probe |
| 192.168.56.1 | /.env | 403 | Sensitive file access blocked |

The Nginx error log confirmed that access to /.env and
/config.bak was denied by configured access rules.

## 4. Detection Method

The following monitoring methods were used:

- Network traffic capture using tcpdump.
- Nginx access log monitoring.
- Nginx error log monitoring.
- Python-based suspicious request detection.

## 5. Security Response

- Nginx denied access to sensitive files.
- Backup-file access was blocked.
- Unavailable administrative and backup paths returned 404.
- Log entries were collected for investigation.
- Automated detection identified suspicious URL patterns.

## 6. Impact Assessment

The controlled tests did not demonstrate unauthorized access
or successful compromise of the web server.

The tested sensitive resources were blocked by Nginx.

No evidence of data disclosure was observed during these tests.

## 7. Recommendations

1. Continue monitoring Nginx access and error logs.
2. Keep sensitive configuration files outside the web root.
3. Maintain restrictions on backup files and directories.
4. Review repeated 403 and 404 responses.
5. Retain packet captures and security logs for investigations.
6. Consider centralized log monitoring for future deployments.

## 8. Conclusion

Blue Team monitoring successfully recorded and identified
suspicious web requests during controlled testing.

Nginx access restrictions prevented access to the tested
sensitive resources.

The packet capture, server logs, and Python detection script
provided evidence of monitoring and detection capabilities.

## 9. Evidence Files

- BLUE_TEAM/01_network_monitoring/webserver_traffic.pcap
- BLUE_TEAM/02_packet_analysis/http_analysis.txt
- BLUE_TEAM/02_packet_analysis/https_analysis.txt
- BLUE_TEAM/03_log_monitoring/nginx_access_original.log
- BLUE_TEAM/03_log_monitoring/nginx_error_original.log
- BLUE_TEAM/03_log_monitoring/nginx_access_after_tests.log
- BLUE_TEAM/03_log_monitoring/nginx_error_after_tests.log
- BLUE_TEAM/04_threat_detection/detect_suspicious_requests.py
- BLUE_TEAM/04_threat_detection/detection_results.txt
