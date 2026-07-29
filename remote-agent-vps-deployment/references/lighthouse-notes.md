# Lighthouse-specific notes

## First access

- Default username: `ubuntu`
- Root SSH is disabled by default for Ubuntu images.
- Password is set from the console. The browser terminal (OrcaTerm) sometimes
  opens with an empty-password login modal even after a password reset; SSH
  directly is more reliable for first access:

```bash
ssh ubuntu@<PUBLIC_IP>
```

## Hardening

```bash
# User
sudo adduser deployuser
sudo usermod -aG sudo deployuser
# SSH keys
ssh-copy-id deployuser@<PUBLIC_IP>
# Then disable ubuntu/root password login
sudo nano /etc/ssh/sshd_config
# PermitRootLogin no, AllowUsers deployuser
sudo systemctl restart sshd
```

## Firewall / WAF

- Tencent console also exposes a Security Group. Allow 22/80/443 inbound there
  as well as OS-level UFW rules to avoid silent lockouts.
