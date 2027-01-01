This is IANA's official list of internet port numbers as a clean CSV: ssh is on port 22, http on 80 and https on 443. IANA is the internet's numbers authority, and services that want an official port register with it. The Service Name and Transport Protocol Port Number Registry, as it is formally called, now lists about 6,300 services with a port number, covering about 6,350 port numbers. Nine in ten assigned ports are below 10,000, and about two-thirds of the 1,024 "system" ports reserved for core services are taken.

## What stands out

- **Most services register for both TCP and UDP**, even if they use only one: http has entries for tcp, udp and sctp.
- **IANA flags unauthorized use on about 40 assigned ports**, where software is known to use a port it never registered.
- **About a thousand service names have no port at all**: they are registered for service discovery (DNS-SD) only.

## Data

- `data/port-numbers.csv`: one row per service name, port and protocol: the name, the port or port range, its first and last port, the transport protocol (tcp, udp, sctp or dccp; unspecified for a few old entries), the description, registration and modification dates where recorded, the reference, IANA's note on unauthorized use, and assignment notes.
- `data/service-names.csv`: the service names registered without a port, with the protocol they name (if any) and the same details.

Unassigned and reserved ranges are left out, as are a handful of ports set aside for private use without a service name, and the registry's assignee and contact columns, which mostly name individual people. Ports are grouped by IANA into system ports (0-1023), user or registered ports (1024-49151) and dynamic or private ports (49152-65535), which are never assigned. A registration says which service may use a port; it does not stop other software using it. Registration dates are blank for most entries made before about 2002.

## Source and licence

IANA, [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml), from its CSV export. IANA and the IETF dedicate the protocol registries to the public domain under [CC0 1.0](https://www.iana.org/help/licensing-terms), and so is this package.

## Upkeep

Updated weekly. A GitHub Actions job fetches the registry every Tuesday, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes.
