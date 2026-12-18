# PURPLE TEAM - FINAL IMPLEMENTATION REPORT

## 1. Project Overview

This project implements and hardens an Nginx web server running on Alpine Linux. The objective is to improve web server security, configure encrypted communication, prevent unauthorized access to sensitive files, and collect evidence of security testing.

## 2. Lab Environment

- Operating System: Alpine Linux 3.24.4
- Web Server: Nginx
- Web Root: /var/www/localhost/htdocs/
- Internal Network: PurpleLAN
- Server IP: 192.168.50.10
- Host-only IP: 192.168.56.101
- HTTP Port: 80
- HTTPS Port: 443
- Gateway: pfSense

## 3. Security Implementations

### 3.1 Nginx Version Hiding
Configured server_tokens off to prevent disclosure of the Nginx version in HTTP responses.

### 3.2 HTTP Security Headers
Configured the following headers:
- X-Frame-Options: SAMEORIGIN
- X-Content-Type-Options: nosniff
- Referrer-Policy: strict-origin-when-cross-origin
- Content-Security-Policy: default-src 'self';

### 3.3 Directory Listing Protection
Disabled directory listing using autoindex off.

### 3.4 Hidden File Protection
Configured Nginx to deny access to hidden files such as .env.

Verification result: HTTP 403 Forbidden.

### 3.5 Backup File Protection
Configured Nginx to deny access to backup file extensions such as .bak, .backup, .old, .orig, .save and .swp.

Verification result: HTTP 403 Forbidden.

### 3.6 HTTP Method Restriction
Configured the HTTPS server to allow GET and HEAD methods while denying other methods.

### 3.7 HTTPS Configuration
Generated a self-signed RSA 2048-bit TLS certificate and configured Nginx to support TLS 1.2 and TLS 1.3.

A TLS 1.3 handshake was successfully verified.

Note: The certificate is self-signed and intended for this isolated lab environment.

### 3.8 HTTP to HTTPS Redirection
Configured HTTP requests to receive a 301 redirect to HTTPS.

Verification:
- HTTP localhost: 301 Moved Permanently
- HTTP server IP: 301 Moved Permanently
- HTTPS request: 200 OK

### 3.9 Logging
Enabled Nginx access and error logging for monitoring and investigation.

## 4. Final Security Verification

| Security Test | Result |
|---|---|
| Nginx configuration test | Successful |
| Nginx service status | Started |
| HTTP port 80 | Listening |
| HTTPS port 443 | Listening |
| HTTPS response | 200 OK |
| HTTP to HTTPS redirect | 301 |
| Security headers | Present |
| Nginx version hiding | Verified |
| Hidden .env file access | 403 Forbidden |
| Backup file access | 403 Forbidden |
| Directory listing | 403 Forbidden |
| TLS handshake | Successful |

## 5. Evidence Location

All collected evidence is stored in:

/root/purpleteam-evidence/

Important evidence files:

- final_nginx_status.txt
- final_https_security.txt
- final_sensitive_file_test.txt
- final_backup_protection.txt
- final_directory_listing.txt
- http_https_redirect.txt
- tls_certificate.txt
- tls_handshake.txt
- default.conf.final
- access.log
- error.log

## 6. Cleanup

Temporary .env, config.bak, and directory-listing test files were removed from the web root.

The final web root contains only index.html.

## 7. Conclusion

The Purple Team web server hardening and final verification tasks were completed successfully.

Nginx is running, HTTP traffic is redirected to HTTPS, security headers are present, and tests confirmed that hidden files, backup files, and directory browsing are blocked.

The collected evidence provides verification of the implemented security controls.

