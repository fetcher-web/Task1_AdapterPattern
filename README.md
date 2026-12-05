# Object Adapter Pattern

CS3610 - Software Engineering
Assignment 2 - Task 1

## Description

This project implements the Object Adapter Pattern
for a smart finance application.

## Implementation

- TaxCalculatorAdapter converts CSV to JSON.
- AccountingAdapter converts XML to JSON.
- CreditAuthorizationAdapter provides JSON data.
- FinancialDataSource defines a common interface.
- ForecastingFinanceModule acts as the client.

The adapters use object composition without
modifying the external modules.

## UML Class Diagram

![UML Class Diagram](diagram.png)

## How to Run

Run `python main.py` in the terminal.