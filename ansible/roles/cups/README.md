# Original CUPS restore

From ansible run `ansible-playbook playbooks/labels.yml -K -e use_minipc_listener=true` for mini-c. Omit the override only on a host assigned the original address. This is a one-time restore. It replaces the active configuration and queues, including all archived alternate files, and restores the original access policies and DNS-SD. The override changes only the active Listen address.

The verified migration archive stays private. SSL was excluded, so existing SSL files are retained. The archive does not supply the Westinghouse raster filter. Verify both physical printers separately. For rollback stop cups.path, cups.socket and cups.service, move /etc/cups aside, move the reported recovery directory's previous folder back to /etc/cups and start the units again.
