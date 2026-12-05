from abc import ABC, abstractmethod
import csv
import json
import xml.etree.ElementTree as ET
from io import StringIO


# External modules (Adaptees)

class TaxCalculator:
    def get_csv_data(self):
        return "income,tax\n5000,750"


class AccountingModule:
    def get_xml_data(self):
        return """
        <accounting>
            <revenue>8000</revenue>
            <expenses>3000</expenses>
        </accounting>
        """


class CreditAuthorizationService:
    def get_credit_data(self):
        return '{"credit_score": 750, "credit_limit": 10000}'


# Target interface

class FinancialDataSource(ABC):

    @abstractmethod
    def get_json_data(self):
        pass


# Concrete Adapters

class TaxCalculatorAdapter(FinancialDataSource):

    def __init__(self, adaptee):
        self.adaptee = adaptee

    def get_json_data(self):
        csv_data = self.adaptee.get_csv_data()
        reader = csv.DictReader(StringIO(csv_data))

        data = [
            {key: float(value) for key, value in row.items()}
            for row in reader
        ]

        return json.dumps(data)


class AccountingAdapter(FinancialDataSource):

    def __init__(self, adaptee):
        self.adaptee = adaptee

    def get_json_data(self):
        xml_data = self.adaptee.get_xml_data()
        root = ET.fromstring(xml_data)

        data = {
            child.tag: float(child.text)
            for child in root
        }

        return json.dumps(data)


class CreditAuthorizationAdapter(FinancialDataSource):

    def __init__(self, adaptee):
        self.adaptee = adaptee

    def get_json_data(self):
        return self.adaptee.get_credit_data()


# Client

class ForecastingFinanceModule:

    def process_data(self, source: FinancialDataSource):
        json_data = source.get_json_data()
        data = json.loads(json_data)

        print(json.dumps(data, indent=4))


# Application

if __name__ == "__main__":

    tax = TaxCalculatorAdapter(TaxCalculator())
    accounting = AccountingAdapter(AccountingModule())
    credit = CreditAuthorizationAdapter(
        CreditAuthorizationService()
    )

    forecasting = ForecastingFinanceModule()

    print("Tax Calculator Data:")
    forecasting.process_data(tax)

    print("\nAccounting Data:")
    forecasting.process_data(accounting)

    print("\nCredit Authorization Data:")
    forecasting.process_data(credit)