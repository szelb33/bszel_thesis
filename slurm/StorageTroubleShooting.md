# Storage troubleshooting

## NFS
Error on some workernode:
``
mount.nfs: mount system call failed
``

Solution on the storage host machine:
```
sudo systemctl restart nfs-server
```
