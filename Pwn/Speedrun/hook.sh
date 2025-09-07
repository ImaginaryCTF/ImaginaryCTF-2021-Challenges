#!/bin/sh

PATH=.:$PATH
cat << EOF >> "${nsjail_cfg}"
mount {
  dst: "/tmp"
  fstype: "tmpfs"
  rw: true
  options: "size=20m"
  nodev: true
  nosuid: true
  noexec: true
}
EOF
