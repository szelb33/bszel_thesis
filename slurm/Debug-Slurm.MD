# SLURM Troubleshooting (slurm-debug)

A concise, practical guide for common SLURM issues.

> **Conventions**
> - Replace placeholders like `{job_id}` and `{nodename}` with real values.
> - Hostnames like `deep22` and `imegyeri-desktop` are examples from the original notes.

---

## 1) Jobs are queued but never start

This may happen after rebooting a node.

1. Check node states:
   ```bash
   sinfo -lNe
   ```
   - If a node’s state is **idle**, that’s good.
   - **Any other state** indicates an issue.

2. Quick fix (example for `deep22`):
   ```bash
   sudo scontrol update NodeName=deep22 State=DOWN Reason=Restart
   sudo scontrol update NodeName=deep22 State=RESUME
   ```
   These commands return the node to **idle**.

3. Set state for all nodes:
   ```bash
   for n in deep09-desktop imegyeri-desktop deep20 deep22 deep23 deep11; do sudo scontrol update NodeName=$n State=Down Reason=Maintanance; echo $n; done
   ```

   ```bash
   for n in deep09-desktop imegyeri-desktop deep20 deep22 deep23 deep11; do sudo scontrol update NodeName=$n State=Resume; echo $n; done
   ```

---

## 2) Node stuck in `drain`

Inspect the node:
```bash
scontrol show node deep22
```
- The **Reason** field usually explains why the node is drained.

---

## 3) Node stuck in `CG` (Completing)

1. Mark the node down with an explicit reason:
   ```bash
   sudo scontrol update NodeName=deep22 State=DOWN Reason="stuck in CG"
   ```
2. Cancel the problematic job:
   ```bash
   scancel {job_id}
   ```

---

## 4) Node remains `idle*` (with an asterisk)

If the node still shows `idle*` after the above, **restart MUNGE** on that node and watch for errors.
- If MUNGE does **not** start cleanly, you likely need to **re‑do the permissions/ownership** steps for MUNGE (see the install guide).

---

## 5) Logs to check (very helpful for debugging)

All primary SLURM logs are here:
```bash
sudo nano /var/log/slurm-llnl/slurmctld.log
sudo nano /var/log/slurm-llnl/slurmd.log
```

---

## 6) Full removal of SLURM and MUNGE

> **Warning:** This wipes packages, config, runtime and logs. Use when a clean re‑install is desired.

```bash
sudo systemctl stop slurmd
sudo systemctl stop slurmctld
sudo systemctl stop munge

sudo apt purge --auto-remove slurm-*
sudo apt purge --auto-remove munge

sudo rm -rf /etc/slurm-llnl*
sudo rm -rf /var/log/slurm-llnl*
sudo rm -rf /var/lib/slurm-llnl*
sudo rm -rf /var/run/slurm-llnl*

sudo rm -rf /etc/munge
sudo rm -rf /var/log/munge
sudo rm -rf /var/lib/munge
sudo rm -rf /var/run/munge

sudo rm -rf /var/spool/slurmctld/clustername
```

---

## 7) GPU `gres` count / detection issues

Sometimes SLURM doesn’t see GPUs on a node. Ensure `gres.conf` is set:

1. Edit the GRES configuration:
   ```bash
   sudo nano /etc/slurm/gres.conf
   ```
2. Example minimal entry:
   ```
   Name=gpu File=/dev/nvidia0
   ```

(Adjust for multiple devices if present.)

---

## 9) Conda commands (as a specific user)

```bash
sudo -u {user} conda info
```
Shows various Conda details for `{user}`.

---

## 10) Adding a new GPU track to SLURM

1. List GPU device files:
   ```bash
   ls -l /dev/nvidia*
   ```
   You should see a pattern like `nvidia0`, `nvidia1`, etc.

2. Edit GRES configuration:
   ```bash
   sudo nano /etc/slurm-llnl/gres.conf
   ```
   Example:
   ```
   Name=gpu Type=default File=/dev/nvidia0
   ```

3. Restart the node daemon:
   ```bash
   sudo systemctl restart slurmd
   ```

4. Resume the node:
   ```bash
   sudo scontrol update nodename={nodename} state=resume
   ```

---

## 11) Using `mergerfs`

Example invocation:
```bash
sudo mergerfs -o defaults,allow_other,use_ino,category.create=mfs,func.getattr=newest /mnt/shared-deep03-01:/home/shared-deep09 /shared-deep09
```

---

## 12) Python multiprocessing: Permission denied error related to Lock

Check permission:
```bash
ls -ld /dev/shm
```
Set permanently the correct permission by adding this to /etc/fstab:
```
none /dev/shm tmpfs rw,nosuid,nodev,noexec 0 0
```

---

### Quick Tips
- After editing SLURM configs (e.g., `slurm.conf`, `gres.conf`), restart relevant daemons (`slurmctld`, `slurmd`).
- Use `sinfo`, `squeue`, and `scontrol show node {nodename}` to verify cluster state rapidly.
