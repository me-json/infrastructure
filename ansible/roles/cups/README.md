# Laser proxies

Before enabling cups_laser_proxies_enabled, set cups_dns_zone in site inventory, verify both records explicitly override any wildcard, and restrict CUPS sharing to authorized clients. Check lpinfo -m for the generic PostScript model. Bulk Laser uses socket printing with PostScript, independent of native AirPrint. Confirm port 9100 and KPDL mode after repair. MICR requires the Brother IPP endpoint online during driverless provisioning.

The role only creates missing queues. It leaves existing settings and server access rules alone. Verify IPP attributes, discovery and a test page on plain stock before client rollout. To roll back, disable the flag and remove only newly created queues with lpadmin -x QUEUE after checking pending jobs.

## Labels

Run playbooks/labels.yml with -K and -e zebra_roll=50x30mm (or 40x20mm, 3x1in, 2x1in) matching loaded stock. Westinghouse stays 4x6in. Override cups_ppd_dir with the trusted local extracted cups/ppd directory when using another checkout. Keep the private originals outside Git. The controller needs Python 3. Missing filters skip individual queues. The saved Westinghouse package was printer-driver-westinghouse 3.13.13, absent from the configuration archive.

Five local PPD checks passed with metadata warnings. Verify actual loaded media, authorized client access and AirPrint discovery separately. The labels play enables IPPS for the listed client networks using the existing wildcard certificate. Rerun after certificate renewal. CUPS browsing is disabled. Restore the saved cupsd.conf and restart CUPS to revert the listener. Reapply the previous roll to undo a size change. Remove only newly created idle queues with lpadmin -x QUEUE.
Listener changes are staged in /etc/cups and checked against the installed cups-files.conf before replacement. Review validator stdout and stderr if rejected.
