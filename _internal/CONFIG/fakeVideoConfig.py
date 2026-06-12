# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：fakeVideoConfig.py
@IDE ：PyCharm
@Time ： 2024/11/28 14:46
@Institution: Hikvision, China
"""
from CONFIG import FAKE_VIDEO_LISTENER_SERVER_PORT

START_FAKE_VIDEO_JSON = {
            "srcHeight": -1,
            "srcWidth": -1,
            "dstHeight": -1,
            "dstWidth": -1,
            "spScale": 0,
            "srcFPS": -1,
            "dstFPS": -1,
            "spPick": 0,
            "formatType": -1,
            "spCheck": 0,
            "goVideoNum": 1,
            "videolist": [
                 {
                    "address": "",
                    "fileId": ""
                }
                ],
            "ip": "",
            "channelNum": -1,
            "channelCapabs": [
                0
            ],
            "maxFPS": 7,
            "devicePort": 41010,
            "isNomal": 0,
            "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VySW5mbyI6ImV5SjBlWEFpT2lKS1YxUWlMQ0poYkdjaU9pSklVekkxTmlKOS5leUpwWkdWdWRHbG1hV05oZEdsdmJpSTZJbXhwZFd4cGJqSTRJaXdpZEdsamEyVjBJam9pVTFRdE1Ua3hOakUyTFZBNVpIWnpkRkEwWkdaeloxbDRURUZVWTJSNExYTnpiM1ZoZEM1b2FXdDJhWE5wYjI0dVkyOXRJaXdpWTNWeWNtVnVkRlJwYldWTmFXeHNhWE1pT2lJeE5qY3pPVEU1TWprNU1qSTJJaXdpZEc5clpXNVVlWEJsSWpvaWJHOW5hVzVVYjJ0bGJpSXNJbVY0Y0NJNk1UWTNNemsyTWpRNU9YMC41Um9adHBNcUFiMGJ3Zmt0MmtzVmxQZFpOQmc0WVdPYU5HX1VJc1pWNE1zIiwiaWRlbnRpZmljYXRpb24iOiJhcHBJZCIsImN1cnJlbnRUaW1lTWlsbGlzIjoiMTY3MzkxOTMwMDA1OSIsInRva2VuVHlwZSI6ImFjY2Vzc1Rva2VuIiwiZXhwIjoxNjczOTY5NzAwfQ.vc92WE9UckGvKLyHC2ViNu90rzQceFj7O5sLzLbT0gM",
            "jobId": "",
            "isLoop": 0,
            "kingIp": ""
        }

START_FAKE_VIDEO_V4_JSON={
	"version":"V1.0.0_20250620",
	"ActionType":"SendData",
	"channelCapabs":[0],
	"channel":0,
	"FakeVideoPort":41010,
	"DataType":1,
	"pvsType":1,
	"formatType":1,
	"videoStreamSd":0,
	"DeviceIP":"10.41.203.32",
    "loginName":"admin",
    "loginPwd":"abcd1234",
	"VideoFmtPorN":"P",
    "JpegStartInterval":3,
    "JpegCapTimesFlag":3,
	"VideoList":[
		{
		"address": "",
		"fileId": ""
		}
    ],
    "isScale":0,
    "jobId":"xxxxx",
	"KingToken":"xxxx",
	"KingIP":""
}

pvsTypeDic={
    "单目":1,
    "雷视融合":2,
    "立体视觉(三目)":3,
    "ATK":4
}

dataTypeDic={
    "yuv":1,
    "raw":2,
    "bin+yuv":3,
    "bin+raw":4
}

pvsFormatTypeDic={
    "NV21":0,
    "NV12":1,
    "h264":2,
    "h265":4
}

videoStreamSdDic={
    "左中右-2":2,
    "左右中-1":1
}


STOP_FAKE_VIDEO_JSON = {
    "ip": ""
}

STOP_FAKE_VIDEO_V4_JSON ={
    "DeviceIP":""
}

GET_TOKEN_URL = "http://nbapi.hiktest.com/api/oauth/v1/token"
GET_TOKEN_BODY = {
    "client_id": "Wud8isJMZDCwPX0Qjj2xAKyPzucXcxX1",
    "client_secret": "0tE7eXsqvKzr2biC4178iAzhECtmwtRn"
}

GET_VIDEO_INFO_FROM_FOLDERID_URL = "http://nbapi.hiktest.com/king-service/v1/calibration-info/v2/folderId/infos"

pvs_cap_code={
    0x10000000:"过视频4.0功能支持",
    0x10000001:"过视频4.0功能不支持",
    0x10000002: "过视频4.0功能已开启",
    0x10000003: "过视频4.0功能已关闭",
    0x10000004: "过视频4.0功能运行中，关闭失败",
    0x10000005: "过视频4.0服务端口开启失败",
    0x10000006: "过视频4.0服务端口关闭失败",
    0x10000007: "过视频4.0功能未使能"
}

pvs_cap_status={
    1:"开启",
    0:"关闭",
    -1:"能力"
}

# 正式环境过视频服务ip及端口
# FAKE_VIDEO_SERVER_ADDRESS_FORMAL_1 = "10.20.99.62:8000"
# FAKE_VIDEO_SERVER_ADDRESS_FORMAL_2 = "10.20.99.69:8000"
# FAKE_VIDEO_SERVER_ADDRESS_FORMAL_1 = "10.20.101.15:8010"
# FAKE_VIDEO_SERVER_ADDRESS_FORMAL_2 = "10.20.101.15:8010"
# # 测试环境过视频服务ip及端口
# FAKE_VIDEO_SERVER_ADDRESS_TEST_1 = "10.20.101.15:8010"
# FAKE_VIDEO_SERVER_ADDRESS_TEST_2 = "10.20.101.15:8010"
