#!/usr/bin/env python
# -*- coding: utf-8 -*-
from __future__ import division

import json
import logging
import random
import requests


def get_random_ip():
    '''Randomly select an IP from the IP proxy pool and return'''
    ip_list = ["114.230.104.175:8089",
               "117.70.49.102:8089",
               "125.87.86.183:8089",
               "114.103.88.117:8089",
               "117.57.93.213:8089",
               "182.34.103.130:9999",
               "117.57.92.198:8089",
               "117.69.237.247:8089",
               "113.124.87.105:9999",
               "117.71.149.89:8089",
               "36.6.145.152:8089",
               "125.87.94.104:8089",
               "125.87.80.110:8089",
               "117.71.155.199:8089",
               "183.164.242.161:8089",
               "114.230.104.175:8089",
               "117.70.49.102:8089",
               "125.87.86.183:8089",
               "114.103.88.117:8089",
               "117.57.93.213:8089",
               "182.34.103.130:9999",
               "117.57.92.198:8089",
               "117.69.237.247:8089",
               "113.124.87.105:9999",
               "117.71.149.89:8089",
               "36.6.145.152:8089",
               "125.87.94.104:8089",
               "125.87.80.110:8089",
               "117.71.155.199:8089",
               "183.164.242.161:8089",
               "114.230.104.175:8089",
               "117.70.49.102:8089",
               "125.87.86.183:8089",
               "114.103.88.117:8089",
               "117.57.93.213:8089",
               "182.34.103.130:9999",
               "117.57.92.198:8089",
               "117.69.237.247:8089",
               "113.124.87.105:9999",
               "117.71.149.89:8089",
               "36.6.145.152:8089",
               "125.87.94.104:8089",
               "125.87.80.110:8089",
               "117.71.155.199:8089",
               "183.164.242.161:8089",
               "114.230.104.175:8089",
               "117.70.49.102:8089",
               "125.87.86.183:8089",
               "114.103.88.117:8089",
               "117.57.93.213:8089",
               "182.34.103.130:9999",
               "117.57.92.198:8089",
               "117.69.237.247:8089",
               "113.124.87.105:9999",
               "117.71.149.89:8089",
               "36.6.145.152:8089",
               "125.87.94.104:8089",
               "125.87.80.110:8089",
               "117.71.155.199:8089",
               "183.164.242.161:8089", ]
    proxy_list = []
    for ip in ip_list:
        proxy_list.append('http://' + ip)
    proxy_ip = random.choice(proxy_list)
    proxies = {'http': proxy_ip}
    return proxies


def test_proxy_validity():
    """测试代理IP是否有效"""
    proxy = get_random_ip()
    test_url = "http://httpbin.org/ip"
    print 'proxy', proxy
    try:
        response = requests.get(test_url, proxies=proxy, timeout=5)
        if response.status_code == 200:
            logging.info("proxy :%s is working" % proxy)
            return True
    except Exception as e:
        print e
    return  False



def check_google_service_status():
    """检查Google Play商店服务状态"""
    test_url = "https://play.google.com"
    try:
        response = requests.get(test_url, timeout=5)
        if response.status_code == 200:
            logging.info("Google Play service is accessible")
            return True
        else:
            logging.warning("Google Play service returned status: %s" % response.status_code)
            return False
    except Exception as e:
        logging.error("Cannot access Google Play: %s" % str(e))
        return False

if __name__ == '__main__':
    # kaby_serial_to_total_term, goofin_serial_to_total_term = {}, {}
    # win_records = [{'serial_id': 'sid1', 'repayment_behavior_fea_data_source': 'kaby', 'total_term': 4}, {'serial_id': 'sid1', 'repayment_behavior_fea_data_source': 'kaby', 'total_term': 4},
    #                {'serial_id': 'sid1', 'repayment_behavior_fea_data_source': 'goofin', 'total_term': 4}, {'serial_id': 'sid1', 'repayment_behavior_fea_data_source': 'goofin', 'total_term': 4},
    #                {'serial_id': 'sid2', 'repayment_behavior_fea_data_source': 'goofin', 'total_term': 4}]
    # for record in win_records:
    #     sid = record['serial_id']
    #     source = record['repayment_behavior_fea_data_source']
    #
    #     target_dict = kaby_serial_to_total_term if source == 'kaby' else goofin_serial_to_total_term
    #     if sid not in target_dict:
    #         target_dict[sid] = {'total_term': record['total_term'], 'paid_count': 0}
    #     target_dict[sid]['paid_count'] += 1
    #
    # all_order_freq = []
    # for term_dict in [kaby_serial_to_total_term, goofin_serial_to_total_term]:
    #     for data in term_dict.values():
    #         if data['total_term'] > 0:
    #             all_order_freq.append(data['paid_count'] / data['total_term'])
    # print 'all_order_freq', all_order_freq
    # print round(sum(all_order_freq) / len(all_order_freq),2) if all_order_freq else 0


    # def merge_datas(datas1, source1, datas2, source2):
    #     all_datas = []
    #     for d1 in datas1:
    #         d1['apply_behavior_fea_data_source'] = source1
    #         all_datas.append(d1)
    #     for d2 in datas2:
    #         d2['apply_behavior_fea_data_source'] = source2
    #         all_datas.append(d2)
    #     return all_datas
    #
    # def merge_datas1(datas1, source1, datas2, source2):
    #     """使用列表推导式，一次构造完整列表"""
    #     return [
    #         dict(d, apply_behavior_fea_data_source=source1) for d in datas1
    #     ] + [
    #         dict(d, apply_behavior_fea_data_source=source2) for d in datas2
    #     ]
    # import  time
    # t1 =time.time()
    # aa = merge_datas1([{'a': 1}, {'a': 2}], 'kaby', [{'a': 3}, {'a': 4}], 'goofin')
    # print 'aa_st', time.time() - t1, '----',aa
    # t2=time.time()
    # bb = merge_datas([], 'kaby', [], 'goofin')
    # print 'bb_st', time.time() - t2, '----',bb

    # def safe_percentile(data, p):
    #     """Python 2.7 兼容的百分位数计算"""
    #     if not data:
    #         return 0.0
    #
    #     try:
    #         # 优先使用numpy
    #         import numpy as np
    #         return float(np.percentile(data, p))
    #     except ImportError:
    #         # numpy不可用时的回退方案
    #         sorted_data = sorted(data)
    #         n = len(sorted_data)
    #
    #         if n == 1:
    #             return float(sorted_data[0])
    #
    #         # 使用线性插值方法
    #         k = (n - 1) * (float(p) / 100.0)
    #         floor_idx = int(k)
    #         ceil_idx = min(floor_idx + 1, n - 1)
    #         frac = k - floor_idx
    #
    #         if floor_idx == ceil_idx:
    #             return float(sorted_data[floor_idx])
    #         else:
    #             return float(sorted_data[floor_idx]) + frac * float(sorted_data[ceil_idx] - sorted_data[floor_idx])
    #
    #
    # hist_exp_vals = [99,100,0,0,0,0]
    # print safe_percentile(hist_exp_vals, 95)
    #
    # print 2/100

    aa = [7377785, 7377787, 7377788, 7377790, 7377791, 7377793, 7377795, 7377796, 7377798, 7377799, 7377803, 7377804, 7377805,77806, 7377807, 7377808, 7377809, 7377814, 7377815, 7377816, 7377820, 7377821, 7377826, 7377827, 7377828, 7377829, 7377832, 7377833, 7377834, 7377835, 7377836, 7377837, 7377838, 7377839, 7377841, 7377843, 7377845, 7377846, 7377848, 7377849, 7377851, 7377853, 7377854, 7377857, 7377859, 7377861, 7377865, 7377866, 7377867, 7377868, 7377870, 7377875, 7377879,
883, 7377884, 7377885, 7377886, 7377888, 7377890, 7377891, 7377894, 7377899, 7377900, 7377902, 7377903, 7377904, 7377905, 7377906, 7377909, 7377911, 7377912, 7377914, 7377915, 7377927, 7377928, 7377930, 7377935, 7377936, 7377937, 7377938, 7377944, 7377945, 7377953, 7377954, 7377955, 7377956, 7377957, 7377958,
3, 7377965, 7377966, 7377968, 7377970, 7377971, 7377972, 7377974, 7377975, 7377977, 7377979, 7377980, 7377981, 7377982, 7377984, 7377985, 7377986, 7377987, 7377989, 7377993, 7377994
, 7377997, 7377998, 7377999, 7378000, 7378002, 7378003, 7378006, 7378007, 7378008, 7378010, 7378013, 7378014, 7378016, 7378017, 7378019, 7378022, 7378025, 7378026, 7378030, 7378031,
 7378034, 7378037, 7378038, 7378039, 7378040, 7378041, 7378042, 7378044, 7378047, 7378048, 7378049, 7378050, 7378051, 7378052, 7378053, 7378054, 7378055, 7378059, 7378060, 7378063,
7378065, 7378066, 7378067, 7378068, 7378069, 7378072, 7378074, 7378075, 7378076, 7378077, 7378078, 7378080, 7378081, 7378082, 7378083, 7378084, 7378085, 7378086, 7378088, 7378089,
378092, 7378093, 7378094, 7378096, 7378101, 7378102, 7378110, 7378111, 7378112, 7378117, 7378118, 7378119, 7378121, 7378122, 7378123, 7378126, 7378127, 7378128, 7378129, 7378130,
78131, 7378134, 7378136, 7378137, 7378139, 7378147, 7378148, 7378149, 7378153, 7378154, 7378155, 7378156, 7378160, 7378166, 7378167, 7378168, 7378172, 7378174, 7378176, 7378178,
8179, 7378180, 7378181, 7378182, 7378183, 7378191, 7378194, 7378195, 7378199, 7378202, 7378205, 7378206, 7378209, 7378213, 7378214, 7378215, 7378216, 7378217, 7378219, 7378220,
221, 7378226, 7378228, 7378233, 7378234, 7378236, 7378237, 7378239, 7378241, 7378242, 7378244, 7378245, 7378246, 7378249, 7378250, 7378256, 7378260, 7378261, 7378262, 7378263,
67, 7378268, 7378269, 7378270, 7378271, 7378273, 7378274, 7378275, 7378276, 7378279, 7378280, 7378283, 7378286, 7378287, 7378288, 7378289, 7378294, 7378296, 7378303, 7378306,
8, 7378309, 7378311, 7378313, 7378315, 7378318, 7378319, 7378320, 7378322, 7378324, 7378327, 7378328, 7378329, 7378332, 7378333, 7378334, 7378335, 7378336, 7378337, 7378338, 7378342, 7378343, 7378344, 7378347, 7378348, 7378350, 7378351, 7378352, 7378354, 7378355, 7378364, 7378365, 7378366, 7378368, 7378370, 7378371, 7378372, 7378375, 7378378,
 7378381, 7378384, 7378385, 7378386, 7378389, 7378390, 7378392, 7378394, 7378395, 7378398, 7378399, 7378401, 7378406, 7378407, 7378409, 7378410, 7378414, 7378415, 7378416,
7378418, 7378419, 7378420, 7378421, 7378423, 7378426, 7378428, 7378429, 7378432, 7378433, 7378440, 7378441, 7378442, 7378443, 7378446, 7378447, 7378450, 7378452, 7378454,
378459, 7378460, 7378461, 7378462, 7378463, 7378465, 7378466, 7378467, 7378469, 7378470, 7378471, 7378472, 7378473, 7378475, 7378476, 7378477, 7378481, 7378482, 7378484, 7378485, 78486, 7378487, 7378488, 7378489, 7378492, 7378496, 7378497, 7378500, 7378502, 7378503, 7378504, 7378505, 7378506, 7378513, 7378514, 7378516, 7378517,  7378532, 7378533, 7378534, 7378535, 7378536, 7378539, 7378540, 7378542, 7378544, 7378545, 7378546, 7378549, 7378551, 7378552, 7378553]
    #
    # import csv
    #
    #
    # # python2.7 用 wb
    # with open("order_ids.csv", "wb") as f:
    #     w = csv.writer(f)
    #     w.writerow(["serial_id"])  # 写表头
    #     for sid in aa:
    #         w.writerow([sid])  # 每一个id单独一行，包成列表


    pp_list = [(100001, 472791, 1788606442),
    (100002, 472791, 1790509719),
    (100003, 479617, 1789593061),
    (100004, 479617, 1789949573),
    (100005, 530705, 1788762936),
    (100006, 530705, 1790293747),
    (100007, 491661, 1789842639),
    (100008, 491661, 1790497658),
    (100009, 493801, 1788838980),
    (100010, 493801, 1791274675),
    (100011, 510323, 1789846345),
    (100012, 510323, 1790013870),
    (100013, 509928, 1790737452),
    (100014, 509928, 1791605167),
    (100015, 482142, 1788684930),
    (100016, 482142, 1791588130),
    (100017, 482851, 1790019981),
    (100018, 482851, 1790721113),
    (100019, 604513, 1791091031),
    (100020, 604513, 1791621392),
    (199799, 520981, 1791768748),
    (199776, 517320, 1791734436)]

    pnew = []
    for i in pp_list:
        param = {'serial_id': i[0], 'user_id': i[1], 'apply_time': i[2]}
        pnew.append(param)
    print json.dumps(pnew)



