# -*- coding: utf-8 -*-
"""
Created on Mon Nov 21 21:37:58 2022

@author: staaf
"""
import json
import os.path
import unittest
import datetime


class TransactionDataSource:

    def __init__(self, dataFileName):
        self.dataFileName = dataFileName
        self.__isloaded = False
        self.__records_by_id = {}
        self.__last_index = 0 # We start the transaction IDs at 0
        

    def load(self):
        if not self.__isloaded and os.path.exists(self.dataFileName):            
            transaction_data = json.load(open(self.dataFileName))
            for key, value in transaction_data.items():
                new_transaction = Transaction.deserialize(self, transaction_id=value["transaction_id"], customer_record_id=value["customer_record_id"], record_id=value["record_id"], amount=value["amount"], date=value["date"])
                self.__records_by_id[new_transaction.transaction_id] = new_transaction
                self.__last_index = max(self.__last_index, self.__records_by_id[int(key)].record_id)
        self.__isloaded = True
 
    
    def create(self, customer_record_id, record_id, amount):
        self.__last_index += 1
        new_transaction = Transaction(self, self.__last_index, customer_record_id, record_id, amount)
        self.__records_by_id[new_transaction.transaction_id] = new_transaction
        return self.__records_by_id[new_transaction.transaction_id]


    def findByCustomerID(self, customer_record_id):
        if self.doesExistByCustomerID(customer_record_id):
            return self.__records_by_id[customer_record_id]
        return None
 
    
    def doesExistByCustomerID(self, customer_record_id):
        return customer_record_id in self.__records_by_id

    def commit(self):
        with open(self.dataFileName, 'w') as file:
            data = {}
            for key, value in self.__records_by_id.items():
                data[key] = value.serialize()
            json.dump(data, file, indent=2)

        
class Transaction:
    
    def __init__(self, repo, transaction_id, customer_record_id, record_id, amount):
        self.__repo = repo
        self.transaction_id = transaction_id
        self.customer_record_id = customer_record_id
        self.record_id = record_id      
        self.amount = amount
        self.date = datetime.datetime.now()
        
    def serialize(self):
        return dict(
            transaction_id = self.transaction_id,
            customer_record_id = self.customer_record_id,
            record_id = self.record_id,
            amount = self.amount,
            date = self.date
        )

    @classmethod
    def deserialize(cls, repo, transaction_id, customer_record_id, record_id, amount, date):
        new_transaction = cls(repo, transaction_id, customer_record_id, record_id, amount)
        new_transaction.date = date
        return new_transaction
