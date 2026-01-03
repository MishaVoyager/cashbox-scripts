import json

service_info_one_ul = r"""
{
    "systemInfo": {
        "softwarePlatform": "Windows",
        "softwareVersion": "Version: Microsoft Windows NT 10.0.19045.0 Platform: Win32NT SP: ",
        "osImageBuildVersion": null,
        "netFrameworkRelease": "528372",
        "softwareUpdates": ["KB5005699"],
        "netCoreCompatible": true
    },
    "appVersions": [
        {
            "appName": "UIRunner",
            "version": "1.0.1641.147"
        },
        {
            "appName": "Service",
            "version": "1.0.2115.6597"
        }
    ],
    "kkmInfo": [
        {
            "inn": "6699000000",
            "modelName": "\u0410\u0422\u041e\u041b 30\u0424",
            "serialNumber": "00106101839351",
            "cashboxRegNumber": "0000000005061194",
            "firmwareVersion": "5.8.20",
            "fiscalled": true,
            "channel": "Unknown",
            "receiptLineWidth": 42,
            "ffdVersion": "Ffd_1_2",
            "ffdKktVersion": "Ffd_1_2",
            "ffdFnVersion": "Ffd_1_2",
            "fnInfo": {
                "fnVersion": "fn 1.2 mgm 05  ",
                "fnNumber": "9999078902015581",
                "regDate": "2023-05-10T11:04:00+05:00",
                "inn": "6699000000",
                "userName": "\u041e\u041e\u041e \"\u0410\u043b\u043a\u043e\"",
                "factAddress": "\u041c\u0430\u043b\u043e\u043f\u0440\u0443\u0434\u043d\u0430\u044f 5",
                "kkmMode": {
                    "encryptData": false,
                    "autonomousMode": false,
                    "automaticMode": false,
                    "usedForServices": true,
                    "usedForBlanks": false,
                    "usedForInternet": false,
                    "usedForExcisableGoods": true,
                    "usedForMarkingCommoditySale": true
                },
                "fnWarnings": [],
                "taxModes": [
                    "common",
                    "simplified",
                    "simplifiedWithExpenses",
                    "commonAgricultural",
                    "patent"
                ],
                "defaultTaxMode": "common",
                "fnExpirationDate": "2050-11-26 23:19:52.426556",
                "regRemainsCnt": 29,
                "regDoneCnt": 1
            },
            "ofdInfo": {
                "ofdInn": "6658497833  ",
                "ofdName": "\u041a\u043e\u043d\u0442\u0443\u0440 \u041d\u0422\u0422",
                "ofdHost": "ofd.testkontur.ru",
                "ofdEmail": "noreplyofd@kontur.ru",
                "ofdPort": 7777,
                "ofdChannel": "EthernetOverTransport"
            },
            "fnsUrl": "nalog.gov.ru",
            "paymentPlace": "\u0410\u043b\u043a\u043e"
        }
    ],
    "additionalInfo": {
        "utcOffset": 5.0,
        "msposSerialNumber": null,
        "screenParameters": {
            "resolution": {
                "resolutionWidth": 1536,
                "resolutionHeight": 864
            },
            "screenSize": {
                "screenWidth": 509,
                "screenHeight": 286
            }
        },
        "utmInfo": {
            "utmVersion": "4.2.0b002562"
        }
    },
    "timestamp": "2023-10-17 23:19:52.426556"
}
"""

service_info_two_ul = r"""
{
    "systemInfo": {
      "softwarePlatform": "Windows",
      "softwareVersion": "Version: Microsoft Windows NT 10.0.19045.0 Platform: Win32NT SP: ",
      "osImageBuildVersion": null,
      "netFrameworkRelease": "528372",
      "softwareUpdates": ["KB5005699"],
      "netCoreCompatible": true
    },
    "appVersions": [
      {
        "appName": "UIRunner",
        "version": "1.0.1641.147"
      },
      {
        "appName": "Service",
        "version": "1.0.1969.6120"
      }
    ],
    "kkmInfo": [
      {
        "inn": "6699000000",
        "modelName": "KKT_VIKI_PRINT_80_PLUS",
        "serialNumber": "0495006316",
        "cashboxRegNumber": "0000000005064414",
        "firmwareVersion": "665.3.6",
        "fiscalled": true,
        "channel": "COM11",
        "receiptLineWidth": 64,
        "ffdVersion": "Ffd_1_0_5",
        "ffdKktVersion": "Ffd_1_0_5",
        "ffdFnVersion": "Ffd_1_0_5",
        "fnInfo": {
          "fnVersion": "fn debug V 2.12",
          "fnNumber": "9999078902005373",
          "regDate": "2023-01-13T00:00:00+05:00",
          "inn": "6699000000",
          "userName": "ООО \"Алко\"",
          "factAddress": "Малопрудная 5",
          "kkmMode": {
            "encryptData": false,
            "autonomousMode": false,
            "automaticMode": false,
            "usedForServices": true,
            "usedForBlanks": false,
            "usedForInternet": false,
            "usedForExcisableGoods": true,
            "usedForMarkingCommoditySale": false
          },
          "fnWarnings": [],
          "taxModes": [
            "Common",
            "Simplified",
            "SimplifiedWithExpenses",
            "CommonAgricultural",
            "Patent"
          ],
          "defaultTaxMode": "Common",
          "fnExpirationDate": "2050-04-27T00:00:00+05:00",
          "regRemainsCnt": -1,
          "regDoneCnt": -1
        },
        "ofdInfo": {
          "ofdInn": "6658497833  ",
          "ofdName": "Контур НТТ",
          "ofdHost": "ofd.testkontur.ru",
          "ofdEmail": "noreplyofd@kontur.ru",
          "ofdPort": 7777,
          "ofdChannel": null
        },
        "fnsUrl": "www.nalog.gov.ru",
        "paymentPlace": "Алко"
      },
      {
        "inn": "992570272700",
        "modelName": "АТОЛ 30Ф",
        "serialNumber": "00106100588418",
        "cashboxRegNumber": "0000000004027411",
        "firmwareVersion": "3.0.4555",
        "fiscalled": true,
        "channel": "Unknown",
        "receiptLineWidth": 32,
        "ffdVersion": "Ffd_1_0_5",
        "ffdKktVersion": "Ffd_1_0_5",
        "ffdFnVersion": "Ffd_1_0_5",
        "fnInfo": {
          "fnVersion": "fn debug V 2.12",
          "fnNumber": "9999078902001079",
          "regDate": "2023-05-10T10:56:00+05:00",
          "inn": "992570272700",
          "userName": "ООО Алко",
          "factAddress": "Малопрудная 5",
          "kkmMode": {
            "encryptData": false,
            "autonomousMode": false,
            "automaticMode": false,
            "usedForServices": true,
            "usedForBlanks": false,
            "usedForInternet": false,
            "usedForExcisableGoods": false,
            "usedForMarkingCommoditySale": false
          },
          "fnWarnings": [],
          "taxModes": [
            "Common",
            "Simplified",
            "SimplifiedWithExpenses",
            "CommonAgricultural",
            "Patent"
          ],
          "defaultTaxMode": "Common",
          "fnExpirationDate": "2050-08-22T00:00:00+05:00",
          "regRemainsCnt": 29,
          "regDoneCnt": 1
        },
        "ofdInfo": {
          "ofdInn": "6658497833  ",
          "ofdName": "Контур ОФД",
          "ofdHost": "ofd.testkontur.ru",
          "ofdEmail": "noreplyofd@kontur.ru",
          "ofdPort": 7777,
          "ofdChannel": "EthernetOverTransport"
        },
        "fnsUrl": "nalog.gov.ru",
        "paymentPlace": "Алко"
      }
    ],
    "additionalInfo": {
      "utcOffset": 5,
      "msposSerialNumber": null,
      "screenParameters": {
        "resolution": {
          "resolutionWidth": 1536,
          "resolutionHeight": 864
        },
        "screenSize": {
          "screenWidth": 509,
          "screenHeight": 286
        }
      },
      "utmInfo": null
    },
    "timestamp": "2023-05-24T13:56:07.02379+05:00"
  }
"""

shift_one_ul = r"""
{
    "id": "7303d624-3cb8-4014-b1d5-9d085f21fc95",
    "number": "3",
    "openInfo": {
        "openShiftLegalEntities": [
            {
                "legalEntityId": "e8992be8-7031-4f60-8c7f-3a77846d9bf3",
                "openShiftKkm": {
                    "kkmRegistrationStatus": "success",
                    "fiscalInfo": {
                        "moneyInKkm": 82202.53,
                        "cashboxRegNumber": "0000000005061194",
                        "fnSerialNumber": "9999078902015581",
                        "fiscalDocumentNumber": 354,
                        "documentDate": "2023-10-18T00:31:00+05:00",
                        "fiscalDocumentSign": 1568387330,
                        "kkmShiftNumber": 97,
                        "ofdStalledInfo": {
                            "firstStalledDocNum": 354,
                            "firstStalledDocDate": "2023-10-18T00:31:00+05:00",
                            "stalledDocCnt": 1
                        }
                    }
                },
                "moneyInCashbox": 0.0
            }
        ],
        "openDateTime": "2023-10-18T00:31:25.3557142+05:00",
        "cashier": {
            "id": "96fce2e7-f12a-40f3-9ab7-7a3e20c09de9",
            "name": "\u041a\u0430\u0441\u0441\u0438\u0440\u0438\u0449\u0435",
            "inn": null,
            "role": "administrator"
        }
    },
    "closeInfo": {
        "closeShiftLegalEntities": [
            {
                "legalEntityId": "e8992be8-7031-4f60-8c7f-3a77846d9bf3",
                "closeShiftKkm": {
                    "kkmRegistrationStatus": "success",
                    "fiscalInfo": {
                        "receiptCount": 0,
                        "fiscalDocumentCount": 0,
                        "fiscalTotals": {
                            "sales": 0.0,
                            "salesByCash": 0.0,
                            "salesByCard": 0.0,
                            "returns": 0.0,
                            "returnsByCash": 0.0,
                            "returnsByCard": 0.0,
                            "cashIns": 0.0,
                            "cashOuts": 0.0,
                            "corrIns": 0.0,
                            "corrOuts": 0.0,
                            "salesByPrepaid": 0.0,
                            "moneyInCashbox": 82202.53
                        },
                        "cashboxRegNumber": "0000000005061194",
                        "fnSerialNumber": "9999078902015581",
                        "fiscalDocumentNumber": 254,
                        "documentDate": "2023-10-18 00:33:21.741080",
                        "fiscalDocumentSign": 681192725,
                        "kkmShiftNumber": 97,
                        "ofdStalledInfo": null
                    }
                },
                "totals": {
                    "sales": 0.0,
                    "salesByCash": 0.0,
                    "salesByCard": 0.0,
                    "returns": 0.0,
                    "returnsByCash": 0.0,
                    "returnsByCard": 0.0,
                    "cashIns": 0.0,
                    "cashOuts": 0.0,
                    "corrIns": 0.0,
                    "corrOuts": 0.0,
                    "salesByPrepaid": 0.0,
                    "moneyInCashbox": 0.0
                }
            }
        ],
        "lastReceiptNum": 0,
        "closeDateTime": "2023-10-18 00:33:21.741080",
        "cashier": {
            "id": "96fce2e7-f12a-40f3-9ab7-7a3e20c09de9",
            "name": "\u041a\u0430\u0441\u0441\u0438\u0440\u0438\u0449\u0435",
            "inn": null,
            "role": "administrator"
        },
        "encashment": false
    },
    "state": "closed"
}
"""

shift_two_ul = r"""
{
    "id": "63d6f6ed-0f79-4193-9437-d15e9cea7314",
    "number": 1,
    "openInfo": {
      "openShiftLegalEntities": [
        {
          "legalEntityId": "5214e151-11fc-466f-9f7e-80c44b405234",
          "openShiftKkm": {
            "kkmRegistrationStatus": 1,
            "fiscalInfo": {
              "moneyInKkm": 283.0,
              "cashboxRegNumber": "0000000005032008    ",
              "fnSerialNumber": "9999078902012724",
              "fiscalDocumentNumber": 67,
              "documentDate": "2023-10-13T15:10:00+05:00",
              "fiscalDocumentSign": 1442058435,
              "kkmShiftNumber": 27,
              "ofdStalledInfo": {
                "firstStalledDocNum": 53,
                "firstStalledDocDate": "2023-09-27T15:15:00+05:00",
                "stalledDocCnt": 15
              }
            }
          },
          "moneyInCashbox": 0.0
        },
        {
          "legalEntityId": "8568100e-0150-4e77-a926-8384cf50c8cb",
          "openShiftKkm": {
            "kkmRegistrationStatus": 1,
            "fiscalInfo": {
              "moneyInKkm": 0.00,
              "cashboxRegNumber": "0000000001004455",
              "fnSerialNumber": "9999078902007370",
              "fiscalDocumentNumber": 83,
              "documentDate": "2023-10-12T16:32:28+05:00",
              "fiscalDocumentSign": 0,
              "kkmShiftNumber": 29,
              "ofdStalledInfo": {
                "firstStalledDocNum": 83,
                "firstStalledDocDate": "2023-10-13T00:00:00+05:00",
                "stalledDocCnt": 1
              }
            }
          },
          "moneyInCashbox": 0.0
        }
      ],
      "openDateTime": "2023-10-13T15:10:02.8963117+05:00",
      "cashier": {
        "id": "fd1da2d3-4cc2-4b7f-bce2-8e954ff6663b",
        "name": "Главный",
        "inn": null,
        "role": 0
      }
    },
    "closeInfo": {
      "closeShiftLegalEntities": [
        {
          "legalEntityId": "5214e151-11fc-466f-9f7e-80c44b405234",
          "closeShiftKkm": {
            "kkmRegistrationStatus": 1,
            "fiscalInfo": {
              "receiptCount": 0,
              "fiscalDocumentCount": 2,
              "fiscalTotals": {
                "sales": 0.0000,
                "salesByCash": 0.0000,
                "salesByCard": 0.0000,
                "returns": 0.0000,
                "returnsByCash": 0.0000,
                "returnsByCard": 0.0000,
                "cashIns": 0.0000,
                "cashOuts": 0.0000,
                "corrIns": 0.0,
                "corrOuts": 0.0,
                "salesByPrepaid": 0.0000,
                "moneyInCashbox": 283.0
              },
              "cashboxRegNumber": "0000000005032008    ",
              "fnSerialNumber": "9999078902012724",
              "fiscalDocumentNumber": 68,
              "documentDate": "2023-10-13T19:21:00+05:00",
              "fiscalDocumentSign": 1052829174,
              "KkmShiftNumber": 27,
              "ofdStalledInfo": null
            }
          },
          "totals": {
            "sales": 0.0,
            "salesByCash": 0.0,
            "salesByCard": 0.0,
            "returns": 0.0,
            "returnsByCash": 0.0,
            "returnsByCard": 0.0,
            "cashIns": 0.0,
            "cashOuts": 0.0,
            "corrIns": 0.0,
            "corrOuts": 0.0,
            "salesByPrepaid": 0.0,
            "moneyInCashbox": 0.0
          }
        },
        {
          "legalEntityId": "8568100e-0150-4e77-a926-8384cf50c8cb",
          "closeShiftKkm": {
            "kkmRegistrationStatus": 1,
            "fiscalInfo": {
              "receiptCount": 0,
              "fiscalDocumentCount": 2,
              "fiscalTotals": {
                "sales": 0.00,
                "salesByCash": 0.00,
                "salesByCard": 0.00,
                "returns": 0.00,
                "returnsByCash": 0.00,
                "returnsByCard": 0.00,
                "cashIns": 0.00,
                "cashOuts": 0.00,
                "corrIns": 0.0,
                "corrOuts": 0.0,
                "salesByPrepaid": 0.00,
                "moneyInCashbox": 0.00
              },
              "cashboxRegNumber": "0000000001004455",
              "fnSerialNumber": "9999078902007370",
              "fiscalDocumentNumber": 84,
              "documentDate": "2023-10-13T19:20:13+05:00",
              "fiscalDocumentSign": 0,
              "kkmShiftNumber": 29,
              "ofdStalledInfo": null
            }
          },
          "totals": {
            "sales": 0.0,
            "salesByCash": 0.0,
            "salesByCard": 0.0,
            "returns": 0.0,
            "returnsByCash": 0.0,
            "returnsByCard": 0.0,
            "cashIns": 0.0,
            "cashOuts": 0.0,
            "corrIns": 0.0,
            "corrOuts": 0.0,
            "salesByPrepaid": 0.0,
            "moneyInCashbox": 0.0
          }
        }
      ],
      "lastReceiptNum": 0,
      "closeDateTime": "2023-10-13T19:20:18.3411659+05:00",
      "cashier": {
        "id": "fd1da2d3-4cc2-4b7f-bce2-8e954ff6663b",
        "name": "Главный",
        "inn": null,
        "role": 0
      },
      "encashment": true
    },
    "state": 2
  }
"""


def get_service_info_one_ul():
    return json.loads(service_info_one_ul)


def get_service_info_two_ul():
    return json.loads(service_info_two_ul)


def get_shift_one_ul():
    return json.loads(shift_one_ul)


def get_shift_two_ul():
    return json.loads(shift_two_ul)
