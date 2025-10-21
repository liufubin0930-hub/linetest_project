import requests
import json
from funtion.pymysql_connect import line_mysql

select_sql = "SELECT a.phone,b.line_id FROM tb_line_user a INNER JOIN tb_third_line b ON a.line_id = b.line_id WHERE a.group_id = '12050'"

def get_message_box(lineId):
    """调用line消息计费盒子接口"""
    request_data = {
        "lineId": lineId
    }
    request_url = "http://test.lineyk.xin:8081/lineInfo/line/api/getMessageBoxes"
    response = requests.request("POST", request_url, json=request_data)
    return response.json()
    # print(response.text)

def get_message_num():
    sql_result = line_mysql(select_sql)
    for item in sql_result:
        lineId = item["line_id"]
        request_res = get_message_box(lineId)
        item['message_num'] = len(request_res['success']['messageBoxesInfoList'])
        print(item)


get_message_num()