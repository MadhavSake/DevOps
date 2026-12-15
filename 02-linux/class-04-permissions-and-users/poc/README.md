# POC 04: A shared team folder with least privilege

**Goal:** Create two users and a group, then build a folder only that group can use.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). Cost: free.

## Steps

1. Create the group and users (set simple throwaway passwords, or press Enter through the questions):

   ```bash
   sudo groupadd devops
   sudo adduser --disabled-password --gecos "" alice
   sudo adduser --disabled-password --gecos "" bob
   sudo adduser --disabled-password --gecos "" carol
   sudo usermod -aG devops alice
   sudo usermod -aG devops bob
   id alice; id bob; id carol
   ```

   Expected: alice and bob show `devops` in their groups. carol does not.

2. Create the shared folder:

   ```bash
   sudo mkdir -p /srv/team-project
   sudo chown root:devops /srv/team-project
   sudo chmod 770 /srv/team-project
   ls -ld /srv/team-project
   ```

   Expected: `drwxrwx--- ... root devops ...`

3. Test access as each user:

   ```bash
   sudo -u alice touch /srv/team-project/alice.txt && echo "alice: OK"
   sudo -u bob   touch /srv/team-project/bob.txt   && echo "bob: OK"
   sudo -u carol touch /srv/team-project/carol.txt || echo "carol: denied (expected)"
   sudo -u carol ls /srv/team-project || echo "carol cannot list (expected)"
   ```

4. Look at who owns the files, and notice that the group on each new file is the user's own group, not `devops`:

   ```bash
   ls -l /srv/team-project
   ```

5. Make new files inherit the `devops` group using setgid:

   ```bash
   sudo chmod g+s /srv/team-project
   ls -ld /srv/team-project
   sudo -u alice touch /srv/team-project/alice2.txt
   ls -l /srv/team-project
   ```

   Expected: the folder shows `drwxrws---` (the `s`), and `alice2.txt` has group `devops`.

6. Practice a script permission:

   ```bash
   echo -e '#!/usr/bin/env bash\necho "deploy ok"' | sudo tee /srv/team-project/deploy.sh > /dev/null
   sudo chown alice:devops /srv/team-project/deploy.sh
   sudo -u bob /srv/team-project/deploy.sh     # fails: no execute bit
   sudo chmod 750 /srv/team-project/deploy.sh
   sudo -u bob /srv/team-project/deploy.sh     # works
   ```

## Expected output

- alice and bob can create files, carol is denied.
- New files get the `devops` group after setgid.
- `deploy.sh` fails before `chmod 750` and works after.

## Verify

```bash
ls -ld /srv/team-project
getent group devops
```

## Cleanup

```bash
sudo rm -r /srv/team-project
sudo deluser --remove-home alice
sudo deluser --remove-home bob
sudo deluser --remove-home carol
sudo groupdel devops
```

Check each name before you run these.
