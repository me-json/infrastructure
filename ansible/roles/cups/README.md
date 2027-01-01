# Laser proxies

Before enabling cups_laser_proxies_enabled, set cups_dns_zone in site inventory, verify both records explicitly override any wildcard, and restrict CUPS sharing to authorized clients. Check lpinfo -m for the generic PostScript model. Bulk Laser uses socket printing with PostScript, independent of native AirPrint. Confirm port 9100 and KPDL mode after repair. MICR requires the Brother IPP endpoint online during driverless provisioning.

Existing laser drivers are preserved. The labels play reconciles queue descriptions. Verify IPP attributes, discovery and a test page on plain stock before client rollout. To roll back, disable the flag and remove only newly created queues with lpadmin -x QUEUE after checking pending jobs.

## Labels

Edit [printer-sizes.yml](../../printer-sizes.yml) and run `ansible-playbook playbooks/labels.yml -K` from ansible. Each queue offers every size listed. The first is the default. Match the print selection to the physical stock. Change the order to change the default.

The controller uses Python 3 and trusted original PPDs from the local backup outside Git. Override cups_ppd_dir when using another checkout. Missing filters skip individual queues. Westinghouse requires printer-driver-westinghouse 3.13.13 from the old system. Rerun after wildcard certificate renewal. The original cupsd.conf template keeps DNS-SD and web access enabled, with LAN restrictions and local administration. Label locations remain Garage.

Check media-supported and media-default via IPP and verify the device picker and a physical label. Restore the previous list and rerun to roll back sizes. Restore the saved cupsd.conf and restart CUPS to revert the listener.

Remote IPPS access to /printers uses cups_clients in playbooks/labels.yml. Only the configured LAN range is included. VPN clients outside that range need a separate rule. Keep administration local.
