#!/usr/bin/env python3
"""
cleanup.py — 清理 scan-output 目录中没有用到的预扫描子目录，保留所有报告。

用法:
  python cleanup.py <scan-output-dir> [--dry-run]

只删除同时满足以下条件的子目录:
  - 里面全部是 pre-scan.py -d 生成的 .md，且生成后没有任何改动（按文件末尾的标记校验）
  - 没有任何其他文件（HTML、写入了分析的报告、自己放的文件等）

其他内容一律不删除。<scan-output-dir> 不是 pre-scan.py -d 的输出目录时直接报错退出。

选项:
  --dry-run       仅预览要删除的内容，不实际删除
"""

import argparse
import os
import shutil
import sys

from scanner import is_dir_link, is_raw_scan_file

# Windows 上输出被重定向时默认不是 UTF-8，打印中文会报错
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8', errors='backslashreplace')


def is_scan_output(scan_dir):
    """index.md 是否由 pre-scan.py 生成（之后可以追加过分析）"""
    try:
        with open(os.path.join(scan_dir, 'index.md'), 'r', encoding='utf-8') as f:
            return f.readline().startswith('# Scan Index: ')
    except (OSError, ValueError):
        return False


def is_untouched_scan_dir(path):
    """子目录中是否全部是未改动过的预扫描文件"""
    if is_dir_link(path) or not os.path.isfile(os.path.join(path, 'index.md')):
        return False

    def stop(err):
        raise err

    try:
        for dirpath, dirnames, filenames in os.walk(path, onerror=stop):
            if any(is_dir_link(os.path.join(dirpath, d)) for d in dirnames):
                return False
            if not all(is_raw_scan_file(os.path.join(dirpath, f)) for f in filenames):
                return False
    except OSError:
        return False
    return True


def get_cleanup_targets(scan_dir):
    """扫描目录，返回 (待清理的子目录, 保留的子目录)"""
    if not os.path.isdir(scan_dir):
        print(f'错误: 目录不存在: {scan_dir}', file=sys.stderr)
        sys.exit(1)
    if not is_scan_output(scan_dir):
        print(f'错误: 不是 pre-scan.py -d 的输出目录，未删除任何内容: {scan_dir}', file=sys.stderr)
        sys.exit(1)

    to_delete, kept = [], []
    for entry in sorted(os.listdir(scan_dir)):
        full = os.path.join(scan_dir, entry)
        if os.path.isdir(full):
            (to_delete if is_untouched_scan_dir(full) else kept).append(full)
    return to_delete, kept


def format_size(size):
    if size < 1024:
        return f'{size} B'
    elif size < 1024 * 1024:
        return f'{size/1024:.1f} KB'
    else:
        return f'{size/1024/1024:.1f} MB'


def main():
    parser = argparse.ArgumentParser(description='清理 scan-output 中未使用的预扫描子目录')
    parser.add_argument('scan_dir', help='scan-output 目录路径')
    parser.add_argument('--dry-run', action='store_true', help='仅预览，不实际删除')
    args = parser.parse_args()

    dirs, kept = get_cleanup_targets(args.scan_dir)

    if kept:
        print(f'\n保留目录 ({len(kept)} 个，含有分析、HTML 或其他文件):')
        for d in kept:
            print(f'  {os.path.relpath(d, args.scan_dir)}/')

    if not dirs:
        print('\n没有可清理的目录。')
        return

    total_size = 0
    print(f'\n待删除目录 ({len(dirs)} 个):')
    for d in dirs:
        dir_size = sum(
            os.path.getsize(os.path.join(dp, f))
            for dp, _, fns in os.walk(d)
            for f in fns
        )
        total_size += dir_size
        print(f'  [DIR]  {os.path.relpath(d, args.scan_dir)}/  ({format_size(dir_size)})')

    print(f'\n合计: {len(dirs)} 个目录，释放 {format_size(total_size)}')

    if args.dry_run:
        print('\n(--dry-run 模式，未实际删除)')
        return

    # 执行删除
    for d in dirs:
        shutil.rmtree(d)

    print('\n清理完成。')


if __name__ == '__main__':
    main()
