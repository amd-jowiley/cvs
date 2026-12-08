# cluster_key_distribution

Distributes one cluster SSH keypair to every node (SFTP, never on a command line),
authorizes it, writes a marked `Host` block into each node's `~/.ssh/config`, and
verifies node-to-node connectivity. Config: `cvs/input/config_file/cluster_key_distribution/ssh_key_distribute_config.json`.

## Security notes

- The generated `Host` block keeps SSH host-key verification on. The default
  `strict_host_key_checking` is `accept-new`: a peer's key is recorded on first
  contact and a changed key is refused afterwards. `yes` requires the keys to be
  present already. `no` disables verification and lets any host on the network
  impersonate a peer; CVS logs a warning when it is configured and never selects it.
- `known_hosts_file` is empty by default, so OpenSSH's own `~/.ssh/known_hosts` is
  used and nothing already trusted is discarded. Set a path to keep cluster keys apart.
- Before writing `~/.ssh/config` (either `ssh_config_write_mode`), an existing file is
  copied to `~/.ssh/config.cvs.bak` on the node, once: a later run never overwrites that
  copy of the operator's original.
- `known_hosts_file` is written verbatim into the config, so validation accepts only a
  plain path (no whitespace, quotes or control characters) and rejects anything that
  could smuggle in another directive.
- `managed_block` edits only the text between the CVS BEGIN/END markers; `overwrite`
  replaces the whole file.
- The `Host` pattern is derived from the cluster file (or `ssh_config_host_pattern`).
  Check the derived pattern in the log: a short IP prefix such as `10.*` applies the
  block to every host in that range.
