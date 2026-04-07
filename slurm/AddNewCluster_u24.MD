# Add a New SLURM Compute Node

This guide walks you through adding a new node to an existing SLURM cluster.

> **Assumptions**
> - You have SSH access and sudo privileges on the **controller** and **new node**.
> - Your NFS server is `deep21` (as in the example). Adjust hostnames and IPs as needed.
> - Replace placeholders like `{NEW_HOST}`, `{host_ip_address}`, `{hostname}`, `{new_node}` with your actual values.

---

## Table of Contents

- 1) Update `/etc/hosts` on all nodes
- 2) Shared filesystem (NFS)
- 3) MUNGE (authentication for SLURM)
- 4) Install and start SLURM on the new node
- 5) Verification checklist

---

## 1) Update `/etc/hosts` on all nodes

On **every node**, add the new node into `/etc/hosts`.

1. Get the node's primary IP address (run on the **new node**):
   ```bash
   hostname -I | awk '{print $1}'
   ```

2. Edit `/etc/hosts` on **all nodes** and add a line like:
   ```
   {host_ip_address} {hostname}
   ```

   **Example:**
   ```
   10.2.2.9 deep21
   ```

---

## 2) Shared filesystem (NFS)

> These steps follow the provided instructions (installing and enabling `nfs-kernel-server` on the new node).
> If the new node is **only a client**, installing `nfs-common` is usually sufficient, but keep the original steps if you want symmetry.

1. **On the new node**, install NFS and enable the server:
   ```bash
   sudo apt update
   sudo apt install -y nfs-kernel-server
   sudo systemctl enable nfs-server
   sudo systemctl start nfs-server
   ```

2. Create the local mount points on the **new node**:
   ```bash
   sudo mkdir -p /shared
      ```

3. Mount the exported directories from the NFS server (`deep21`) **now**:
   ```bash
   sudo mount deep21:/shared /shared
   ```

4. Make the mounts **persistent** across reboots by editing `/etc/fstab` on the **new node**:
   ```
   deep21:/shared /shared nfs defaults 0 0
   ```

   > **Tip:** Test with `sudo mount -a` after saving to ensure there are no syntax issues.

---

## 3) MUNGE (authentication for SLURM)

1. **Install MUNGE** on the new node:
   ```bash
   sudo apt-get update
   sudo apt-get install -y munge libmunge-dev libmunge2
   ```

2. The install may generate a local key; **remove it** so the cluster uses the controller’s key:
   ```bash
   sudo rm -rf /etc/munge/munge.key
   ```

3. **Copy the controller’s** `munge.key` to the new node and set required permissions/paths:
   ```bash
   # on controller (replace admin_user and new_node as appropriate)
   sudo scp /etc/munge/munge.key admin_user@new_node:~/munge.key

   # on new node
   sudo mv ~/munge.key /etc/munge/munge.key
   sudo chown root:root /run
   sudo chmod 755 /run

   sudo mkdir -p /run/munge
   sudo chown munge:munge /run/munge
   sudo chmod 755 /run/munge

   sudo mkdir -p /var/log/munge
   sudo chown munge:munge /var/log/munge
   sudo chmod 750 /var/log/munge

   sudo chown munge:munge /etc/munge/munge.key
   sudo chmod 400 /etc/munge/munge.key
   ```

4. **Enable and start** the MUNGE service on the new node:
   ```bash
   sudo systemctl enable munge
   sudo systemctl start munge
   # Optional: verify
   systemctl status munge --no-pager
   ```

---

## 4) GPU `gres` count / detection

1. List GPU devices
   ```bash
   ls -l /dev/nvidia*
   ```
   Select those that match this pattern: /dev/nvidia{x}
2. Edit the GRES configuration:
   ```bash
   sudo mkdir /etc/slurm
   sudo touch /etc/slurm/gres.conf
   sudo nano /etc/slurm/gres.conf
   ```
3. Add found devices:
   ```
   Name=gpu File=/dev/nvidia0
   Name=gpu File=/dev/nvidia1
   ...
   ```

## 5) Install and start SLURM on the new node

1. **Install SLURM**:
   ```bash
   sudo apt-get update
   sudo apt-get install -y slurm-wlm
   ```

2. **Create runtime and spool directories** and set ownership (if not already present):
   ```bash
   sudo mkdir -p /var/run
   sudo chown slurm:slurm /var/run
   sudo chmod 755 /var/run

   sudo mkdir -p /var/spool
   sudo chown slurm:slurm /var/spool
   sudo chmod 755 /var/spool

   sudo mkdir -p /var/log/slurm-llnl
   sudo chown slurm:slurm /var/log/slurm-llnl
   sudo chmod 755 /var/log/slurm-llnl

   sudo chown root:root /run
   sudo chmod 755 /run
   ```

3. **Update SLURM config on all nodes**, then copy the updated config from the **controller** to the **new node**:
   ```bash
   # on controller
   sudo nano /etc/slurm/slurm.conf
   ```

   Add the new node definition (replace example values):
   ```
   NodeName={NEW_HOST} CPUs=12 Gres=gpu:1 RealMemory=19456 Sockets=1 CoresPerSocket=6 ThreadsPerCore=2 State=UNKNOWN
   ```

   Ensure the partition includes the new node:
   ```
   PartitionName=all_nodes Nodes=...,{new_node} ...
   ```

   Copy the updated configuration to the new node:
   ```bash
   # on controller (replace admin_user and new_node)
   scp /etc/slurm/slurm.conf admin_user@new_node:~/slurm.conf
   # on the new node
   sudo cp ~/slurm.conf /etc/slurm/slurm.conf
   ```

4. **Enable and start** the SLURM daemon on the new node:
   ```bash
   sudo systemctl enable slurmd
   sudo systemctl start slurmd
   # Optional: verify
   systemctl status slurmd --no-pager
   ```
   After starting the SLURM daemon, you should reboot the new node.

---

## 6) Verification checklist

- **Name resolution:** `getent hosts {hostname}` resolves to the correct IP on all nodes.
- **NFS mounts:** `mount | grep -E 'shared-deep09|shared-anaconda'` shows both mounts on the new node; `df -h` displays expected capacity.
- **MUNGE:** `munge -n | unmunge` works on the new node (and across nodes, if you pipe over SSH).
- **SLURM daemon:** `sinfo` (on controller) lists the new node; `scontrol show node {NEW_HOST}` shows correct resources.
- **Logs:** Check `/var/log/munge/munge.log` and syslog/journal for `slurmd` if issues arise.

---

> **Notes & Tips**
> - After changing `slurm.conf`, restart daemons as needed:
>   ```bash
>   sudo systemctl restart slurmctld    # on controller
>   sudo systemctl restart slurmd       # on compute nodes
>   ```
