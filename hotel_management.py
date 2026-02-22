"""
This module provides classes for managing hotels, customers, and reservations
with persistent storage in JSON files.
"""

import json
import os


class DataManager:
    """Handles file persistence and error management for the system."""

    @staticmethod
    def load_data(filename):
        """Loads data from a JSON file. Returns empty list if error occurs."""
        if not os.path.exists(filename):
            return []
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError) as error:
            print(f"Error loading {filename}: {error}. Continuing...")
            return []

    @staticmethod
    def save_data(filename, data):
        """Saves data to a JSON file."""
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4)
        except IOError as error:
            print(f"Error saving to {filename}: {error}")


class Hotel:
    """Manages Hotel attributes and persistent actions."""
    FILE = "hotels.json"

    def __init__(self, hotel_id, name, location, rooms):
        self.hotel_id = hotel_id
        self.name = name
        self.location = location
        self.rooms = rooms

    @classmethod
    def create_hotel(cls, hotel_id, name, location, rooms):
        """Adds a new hotel to the persistent storage."""
        hotels = DataManager.load_data(cls.FILE)
        hotels.append({
            "hotel_id": hotel_id, "name": name,
            "location": location, "rooms": rooms
        })
        DataManager.save_data(cls.FILE, hotels)

    @classmethod
    def delete_hotel(cls, hotel_id):
        """Removes a hotel from the persistent storage by ID."""
        hotels = DataManager.load_data(cls.FILE)
        hotels = [h for h in hotels if h['hotel_id'] != hotel_id]
        DataManager.save_data(cls.FILE, hotels)

    @classmethod
    def display_hotel(cls, hotel_id):
        """Retrieves and displays hotel information."""
        hotels = DataManager.load_data(cls.FILE)
        hotel = next((h for h in hotels if h['hotel_id'] == hotel_id), None)
        return hotel

    @classmethod
    def modify_hotel(cls, hotel_id, **kwargs):
        """Modifies existing hotel information."""
        hotels = DataManager.load_data(cls.FILE)
        for hotel in hotels:
            if hotel['hotel_id'] == hotel_id:
                hotel.update(kwargs)
        DataManager.save_data(cls.FILE, hotels)


class Customer:
    """Manages Customer attributes and persistent actions."""
    FILE = "customers.json"

    @classmethod
    def create_customer(cls, customer_id, name, email):
        """Creates a new customer record."""
        customers = DataManager.load_data(cls.FILE)
        customers.append({
            "customer_id": customer_id,
            "name": name,
            "email": email
        })
        DataManager.save_data(cls.FILE, customers)

    @classmethod
    def delete_customer(cls, customer_id):
        """Deletes a customer record."""
        customers = DataManager.load_data(cls.FILE)
        customers = [c for c in customers if c['customer_id'] != customer_id]
        DataManager.save_data(cls.FILE, customers)

    @classmethod
    def display_customer(cls, customer_id):
        """Retrieves customer data."""
        customers = DataManager.load_data(cls.FILE)
        return next((c for c in customers if c['customer_id'] == customer_id),
                    None)


class Reservation:
    """Manages Reservation attributes and linking Hotels/Customers."""
    FILE = "reservations.json"

    @classmethod
    def create_reservation(cls, res_id, customer_id, hotel_id):
        """Creates a link between a customer and a hotel."""
        reservations = DataManager.load_data(cls.FILE)
        reservations.append({
            "res_id": res_id,
            "customer_id": customer_id,
            "hotel_id": hotel_id
        })
        DataManager.save_data(cls.FILE, reservations)

    @classmethod
    def cancel_reservation(cls, res_id):
        """Removes a reservation record."""
        reservations = DataManager.load_data(cls.FILE)
        reservations = [r for r in reservations if r['res_id'] != res_id]
        DataManager.save_data(cls.FILE, reservations)
