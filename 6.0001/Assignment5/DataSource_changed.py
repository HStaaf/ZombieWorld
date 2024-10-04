# -*- coding: utf-8 -*-
"""
Created on Fri Nov  4 16:16:17 2022

@author: staaf
"""
import json
import os.path
import re
import unittest

class Customer:
    def __init__(self, repo, record_id, customer, pnr):
        self.__repo = repo
        self.record_id = record_id
        self.customer = customer
        self.pnr = pnr

        
    def serialize(self):
        return dict(
            record_id = self.record_id,
            customer = self.customer, 
            pnr = self.pnr,         
        )
    
    @classmethod
    def deserialize(cls, repo, record_id, customer, pnr):
        return cls(repo, record_id, customer, pnr)
    
    def update(self):
        self.__repo.update(self.__last_index, self.customer)
        
    def delete(self):
        self.__repo.delete(self.__last_index)


class CustomerDataSource:
    def __init__(self, dataFileName):
        self.dataFileName = dataFileName
        self.__isloaded = False
        self.__records = {}
        self.__last_index = 0


    def load(self):
        if not self.__isloaded and os.path.exists(self.dataFileName):
            json_data = json.load(open(self.dataFileName))
            for key, value in json_data.items():
                self.__records[int(key)] = Customer.deserialize(self, record_id=value["record_id"], customer=value["customer"], pnr=value["pnr"])              
                self.__last_index = max(self.__last_index, self.__records[int(key)].record_id)
        self.__isloaded = True

    def create(self, customer, pnr):
        if pnr not in self.__records: #Should this be pnr or __last_index. Also?
            self.__last_index += 1
            self.__records[pnr] = Customer(self, self.__last_index, customer, pnr)
            return self.__records[pnr]
        else:
            print("No duplicate entries allowed")           

    def delete(self, __last_index):
        if self.doesExist(__last_index): 
            self.__records.pop(__last_index)
        else:
            print("No such customer found")

    def update(self, __last_index, customer):
        if self.doesExist(__last_index):
            self.__records[__last_index].customer = customer 
        else:
            print("No such customer found")

    def findByID(self, __last_index):
        if self.doesExist(__last_index):
            return self.__records[__last_index]
        else:
            print("No such customer found")
    
    def findAll(self):
        return list(self.__records.values()) 
    
    def doesExist(self, __last_index):
        return __last_index in self.__records
        
    def commit(self):
        with open(self.dataFileName, 'w') as file:
            data = {}
            for key, value in self.__records.items():
                data[key] = value.serialize()
            json.dump(data, file, indent=2)

            
        
cds = CustomerDataSource("Customers.json") 
cds.create("Johan", 19830818)
cds.commit()
cds.load()






class Bank:
    
    def __init__(self, customersfile):
        self.__customersrepo = CustomerDataSource(customersfile)

    def load(self):
        self.__customersrepo.load()
        
    def commit(self):
        self.__customersrepo.commit()

    def add_customer(self, customer, pnr):
        self.__customersrepo.create(customer, pnr)       
                
    def get_customers(self):
        customers = self.__customersrepo.findAll()
        return [(customer.pnr, customer.customer) for customer in customers]               
    
seb = Bank("Customers.json")
seb.load()
seb.add_customer("Henrik", 1987363)
#seb.commit()
print(seb.get_customers())    
# class Test(unittest.TestCase):
    
    
#     def test_creating_user(self):
#         cds = CustomerDataSource("Customers.json") 
#         cds.create("Henrik",1985)
#         self.assertTrue(cds.doesExist(1))

#     def test_deleting_user(self):
#         cds = CustomerDataSource("Customers.json") 
#         cds.create("Johan",1986)
#         self.assertFalse(cds.delete(1))

#     def test_updating_user(self):
#         cds = CustomerDataSource("Customers.json") 
#         cds.create("Johan",1986)
#         cds.update(1,"Henrik")        
#         self.assertEquals(cds.findByID(1).customer, "Henrik")

# if __name__ == '__main__':
#     unittest.main()
    


        
    
