# Tips and tricks for VS Code to work smoothly
First, install the Remote Development extension to VSCode.

## Check vscode server folder size:
It can help you track the progress of vscode download. Normally, the size of this folder is about 250MB. You may delete this folder if it becomes too large.
```
du -h -d0 /shared-deep09/{USER}/.vscode-server/
```
## Configure SSH keys
It helps to connect without a password.
These commands should be run on your development device(not on the server).
### Generate SSH key
```
ssh-keygen
```
### Copy SSH key to server
```
ssh-copy-id {USER}@deep21
```
After these commands, you should be able to log in without a password simply using: `ssh {USER}@deep21`

## Kill vscode processes
```
pkill -f vscode
```
## More resources:

* [Remote development tips and tricks](https://code.visualstudio.com/docs/remote/troubleshooting#_troubleshooting-hanging-or-failing-connections)
* [SSH key setup](https://www.hostinger.com/tutorials/how-to-set-up-ssh-keys)

## Alternatives to Remote dev
* [SSHFS-WIN](https://github.com/winfsp/sshfs-win)
