from main import make_order_unsuccessful


def test_make_order_unsuccessful_success():
    order = {
        "agent": None,
        "beginDateTime": "2025-02-25T18:00:05.552+05:00",
        "customerInfo": None,
        "direction": "Sale",
        "discounts": [],
        "endDateTime": "2025-02-25T18:00:18.6334724+05:00",
        "id": "a78639ff-c423-4bf9-b8e9-5c3e2703c5e5",
        "isPrepaid": False,
        "nonfiscal": False,
        "number": 20,
        "orderDetails": [],
        "payments": [
            {
                "changeSum": 0.0,
                "contributedAmount": 111.0,
                "legalEntityId": "9c57ef06-5e85-4f91-a22a-b8a1f5fdfba8",
                "paymentType": "CashPayment"
            }
        ],
        "positions": [
            {
                "barCode": None,
                "calculationMode": "FullPayment",
                "discountInfo": {
                    "discountSum": 0.0,
                    "pointsDiscountSum": 0.0
                },
                "finalPricePerUnit": 111.0,
                "id": "45d415d8-ac97-4854-81b2-377d5f6d2ef3",
                "itemCode": None,
                "legalEntityId": "9c57ef06-5e85-4f91-a22a-b8a1f5fdfba8",
                "markCheckResult": None,
                "maxRetailPrice": None,
                "minPriceInfo": None,
                "modificator": None,
                "modificators": [],
                "modificatorsGroups": [],
                "name": "Шоколад",
                "onlineMarkCheckingResultRequisites": None,
                "person": None,
                "positionType": "Product",
                "pricePerUnitBeforeDiscount": 111.0,
                "product": {
                    "barCodes": [],
                    "bottleVolume": 1.0,
                    "externalProductId": {
                        "productId": "1368d8da-d404-4e9d-adbb-e9beadf99937",
                        "versionId": None
                    },
                    "hidden": False,
                    "id": "341a70cf-1308-0ed4-77a9-81cef541e391",
                    "inventCode": "336",
                    "isExcise": False,
                    "isPack": False,
                    "legalEntityId": "9c57ef06-5e85-4f91-a22a-b8a1f5fdfba8",
                    "maxDiscount": 100.0,
                    "measure": "Piece",
                    "minPrice": None,
                    "name": "Шоколад",
                    "price": 100.0,
                    "printText": "Шоколад",
                    "taxMode": "Common",
                    "taxRate": "Vat_18",
                    "type": "Default",
                    "vendorCode": None
                },
                "quantity": 1.0,
                "supplier": None,
                "taxRate": "Vat_18",
                "taxSum": 18.5,
                "totalSum": 111.0,
                "worker": None
            }
        ],
        "registrationInfo": [
            {
                "cashier": {
                    "id": "8fa9a37a-59eb-4b44-bb0a-5f00f9783260",
                    "inn": None,
                    "name": "Вячеслав все права",
                    "role": "Administrator"
                },
                "fiscalInfo": {
                    "cashboxRegNumber": "0000000008033307",
                    "documentDate": "2025-02-25T17:59:30+05:00",
                    "fiscalDocumentNumber": 161,
                    "fiscalDocumentSign": 2478952402,
                    "fnSerialNumber": "9999078902008139",
                    "kkmDocumentNumber": 1,
                    "kkmShiftNumber": 16
                },
                "id": "4aeb0556-faa0-48d8-835a-5d09c835bba3",
                "kkmRegistrationStatus": "Success",
                "legalEntityId": "9c57ef06-5e85-4f91-a22a-b8a1f5fdfba8",
                "positionIds": [
                    "45d415d8-ac97-4854-81b2-377d5f6d2ef3"
                ],
                "registeredPayments": [
                    {
                        "amount": 111.0,
                        "type": "CashPayment"
                    }
                ],
                "shiftId": "b0ad7e00-c53b-4261-8882-3a2c2b914b81",
                "taxMode": "Common",
                "taxSum": 18.5,
                "tradeCompleted": True,
                "type": "KkmRegistrationInfo"
            }
        ],
        "relations": [],
        "status": "Finished",
        "totalSum": 111.0
    }
    order = make_order_unsuccessful(order)
    assert order["registrationInfo"][0]["kkmRegistrationStatus"] == "Error"
    assert order["registrationInfo"][0]["type"] == "NoKkmRegistrationInfo"
    assert "fiscalInfo" not in order["registrationInfo"][0]
    assert order["relations"] == []
