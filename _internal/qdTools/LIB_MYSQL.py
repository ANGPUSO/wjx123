# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_MYSQL.py
@IDE ：PyCharm
@Time ： 2024/5/31 11:04
@Institution: Hikvision, China
"""

# -*- coding: utf-8 -*-
import sys
import os
import threading

if sys.platform == 'win32':
    import MySQLdb
else:
    import mysql.connector
import traceback


class LIB_MYSQL(object):
    _instance_lock = threading.Lock()

    def __init__(self, db_name=''):
        pass

    def __new__(cls, *args, **kwargs):
        print(args, kwargs)
        if not hasattr(LIB_MYSQL, "_instance"):
            with LIB_MYSQL._instance_lock:
                if not hasattr(LIB_MYSQL, "_instance"):
                    LIB_MYSQL._instance = object.__new__(cls)
                    if args:
                        LIB_MYSQL._instance._connect(args[0])
                    else:
                        LIB_MYSQL._instance._connect()
        return LIB_MYSQL._instance

    def _connect(self, db_name=''):
        try:
            self.db_ip = '10.41.249.231'
            self.db_user = 'pyer'
            self.db_pwd = 'py_mysql_2021'  # 数据库登录密码
            if db_name:
                self.db_name = db_name
            else:
                if os.environ.get('__at_debug__'):
                    self.db_name = 'atdb_test'
                else:
                    self.db_name = 'atdb'  # 数据库名称

            self.db_autocommit = True
            self.db = None
            self.cursur = None
            print(f'Connect Mysql Server {self.db_ip}.{self.db_name}...')
            if sys.platform == 'win32':
                self.db = MySQLdb.connect(self.db_ip, self.db_user, self.db_pwd, self.db_name, charset='utf8',
                                          autocommit=self.db_autocommit)  # 不兼容ubuntu python3环境
            else:
                self.db = mysql.connector.connect(host=self.db_ip, user=self.db_user, passwd=self.db_pwd,
                                                  database=self.db_name, auth_plugin="mysql_native_password",
                                                  buffered=True)
            self.cursor = self.db.cursor()
            self.db.autocommit = self.db_autocommit
            return True
        except Exception as e:
            print(traceback.format_exc())
            return "[ERROR] %s" % str(e)

    def execute_replay(self, sql):
        for i in range(2):
            try:
                sql = sql.strip()
                self.cursor.execute(sql)
                print(self.db.in_transaction)
                if sql[:6].upper() == "SELECT":  # mysql.connector在数据量大时查询指定列的顺序与实际不同时会出现数据不全的情况，列的顺序必须与实际一样
                    results = self.cursor.fetchall()
                else:
                    results = self.cursor.lastrowid
                return results
            except Exception as e:
                print(traceback.format_exc())
                # self.db.rollback()
                if 'weakly-referenced object no longer exists' in str(e) and i == 0:
                    self._connect()
                    continue

                return "[ERROR] %s" % str(e)

    def execute_no_replay(self, sql):
        try:
            self.cursor.execute(sql)
            return ''
        except Exception as e:
            print(traceback.format_exc())
            return "[ERROR] %s" % str(e)

    def execute_replay_transaction(self, sql):
        '''主动开启事务的执行'''
        try:
            self.db.start_transaction()
            print(f'after start: in_transaction={self.db.in_transaction}')
            results = self.execute_replay(sql)
            self.db.commit()
            print(f'after commit: in_transaction={self.db.in_transaction}')
            return results
        except Exception as e:
            print(traceback.format_exc())
            self.db.rollback()
            return "[ERROR] %s" % str(e)

    def __del__(self):
        if self.db:
            self.db.close()


if __name__ == "__main__":
    msql = LIB_MYSQL('test_atdb')
    sql = "select DateTime,PowerNum from dev_lowpower_infor where IP='192.168.11.108' AND Type=0 AND (DateTime BETWEEN '2022-12-27 00:00:00' AND '2022-12-27 23:59:59')"
    sql = "select DateTime,PowerNum,ColdStart from dev_lowpower_infor where IP='192.168.11.108' AND Type=0 AND (DateTime BETWEEN '2022-12-27 00:00:00' AND '2022-12-27 23:59:59')"
    # for i in range(2,57):
    #     sql = f"insert into nas_use_info (nas_path,nas_ip,nas_type) values ('/nas/auto_{i}/auto_{i}','10.65.213.250','NFS')"

    #     ret = msql.execute_replay(sql)
    #     print(ret)
    sql = f"UPDATE nas_use_info SET dev_ip='13.1.1.1' WHERE ID = 203"
    ret = msql.execute_transaction_replay(sql)
    # msql.db.close()
    # msql._connect()
    # sql = " select PowerNum,DateTime from dev_lowpower_infor where IP='192.168.11.108' AND Type=0 AND (DateTime BETWEEN '2022-12-27 00:00:00' AND '2022-12-27 23:59:59')"

    # ret = msql.execute_replay(sql)
    # print(len(ret))
    # msql.db.close()
    # msql._connect()


