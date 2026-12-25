#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Author: zhanghaiyun
@Time: 2026/12/2 16:38  
"""
import os
import csv

DOWNLOADS_DIR = os.path.expanduser('~/Downloads')
FIRST_LOAN_CSV = os.path.join(DOWNLOADS_DIR, 'kaby首贷新样本.csv')
RENEW_LOAN_CSV = os.path.join(DOWNLOADS_DIR, 'kaby续贷新样本.csv')
OUTPUT_CSV = os.path.join(DOWNLOADS_DIR, 'kaby新样本.csv')


def merge_csv():
    """
    将两个文件合并成一个文件，下载中的 kaby首贷新样本.csv kaby续贷新样本.csv，
    要求直接按照顺序添加

    :return:
    """
    input_files = [FIRST_LOAN_CSV, RENEW_LOAN_CSV]
    for path in input_files:
        if not os.path.exists(path):
            raise IOError('file not found: {}'.format(path))

    total_rows = 0
    with open(OUTPUT_CSV, 'w') as out_f:
        writer = None
        for idx, path in enumerate(input_files):
            with open(path, 'r') as in_f:
                reader = csv.reader(in_f)
                header = next(reader)
                if idx == 0:
                    writer = csv.writer(out_f, lineterminator='\n')
                    writer.writerow(header)
                for row in reader:
                    if not row:
                        continue
                    writer.writerow(row)
                    total_rows += 1

    print('merged {} files -> {}'.format(len(input_files), OUTPUT_CSV))
    print('total data rows: {}'.format(total_rows))
    return OUTPUT_CSV


if __name__ == '__main__':
    merge_csv()
