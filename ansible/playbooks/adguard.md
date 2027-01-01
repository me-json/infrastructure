# AdGuard bootstrap

Run from ansible with ansible-playbook playbooks/adguard.yml --limit minipc -K. Requires existing host-network container and mounted dataset. Shared settings and printer records are encrypted in inventory/group_vars/all/adguard.yml. Admin port 8080 matches the proxy. Keep DHCP unchanged until local and public queries pass from client networks.

Existing files are preserved on reruns. If startup fails, leave DHCP unchanged and inspect container status locally. To return to setup, stop only AdGuard, move only the newly created configuration into protected storage and start the same container.
