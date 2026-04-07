# Prerequisite
Ask for the VPN key from this email address: vpnadmin@inf.u-szeged.hu, and put Istvan in CC. Here is an example email that you might translate into Hungarian:
```
Dear VPN Administrator,

I hope this message finds you well. I am writing to request the generation of a VPN key to enable my access to the GPU servers for my ongoing research project supervised by Istvan Megyeri. Access to the GPU resources is essential for running computational workloads and experiments that are a core part of this research.

Thank you very much for your support and assistance.

Best regards,
[Your Full Name]
```

# Instuctions for installing OpenVPN
1. Download and install needed version: https://openvpn.net/community-downloads/. Tested versions:
 * OpenVPN 2.5.8 - Windows 64-bit MSI installer
 * OpenVPN 2.6.14 - Windows 64-bit MSI installer
 * OpenVPN 2.6.15 - Windows 64-bit MSI installer
 * TODO: update if you test a newer version
2. Open OpenVPN(It will show you most probably a warning related to configs) in the taskbar
3. Check config location via: right clik > settings >  Advanced > Configuration files > Folder
4. Then copy all the files to the location obtained in step 3
5. Right click on openvpn in the taskbar, then connect
6. Optionally you might restart the computer
7. Paste your credetnials - ready for use

# Test connection
You can try to connect via:
```
ssh [username]@deep21.inf.u-szeged.hu
```
