# seed.py
import os
import django
import datetime

# Configure standard environmental variables to bridge into Django settings context
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medshopee.settings')
django.setup()

from store.models import Category, Medicine

def inject_mock_pharmacy_data():
    print("Starting automated database injection process...")
    
    # 1. Clear out old entries to prevent duplicates
    Medicine.objects.all().delete()
    Category.objects.all().delete()

    # 2. Build explicit medical domain divisions
    categories_data = {
        "Analgesics": "Pain relief formulations and anti-inflammatory assets.",
        "Antibiotics": "Bacterial mitigation agents and microbial countermeasures.",
        "Cardiovascular": "Hypertension, statins, and circulation infrastructure management.",
        "Vitamins & Supplements": "Nutritional balances, organic structural support components."
    }

    created_categories = {}
    for name, desc in categories_data.items():
        cat, created = Category.objects.get_or_create(name=name, description=desc)
        created_categories[name] = cat

    # 3. Comprehensive inventory dataset definition
    medicines_list = [
        {
            "name": "Paracetamol Pro 500mg",
            "category": created_categories["Analgesics"],
            "generic_name": "Acetaminophen",
            "manufacturer": "GlaxoSmithKline LLC",
            "price": 4.50,
            "stock_quantity": 120,
            "requires_prescription": False,
            "expiry_date": datetime.date.today() + datetime.timedelta(days=400),
            "description": "Standard systemic analgesic and antipyretic compound designed for rapid headache relief, fever mitigation, and temporary pain threshold extensions."
        },
        {
            "name": "Amoxicillin Trihydrate",
            "category": created_categories["Antibiotics"],
            "generic_name": "Amoxicillin",
            "manufacturer": "Pfizer Labs Inc.",
            "price": 18.25,
            "stock_quantity": 45,
            "requires_prescription": True,
            "expiry_date": datetime.date.today() + datetime.timedelta(days=45), # Expiring soon!
            "description": "Broad-spectrum beta-lactam antibiotic used to neutralize bacterial cell wall syntheses across standard respiratory and systemic infections."
        },
        {
            "name": "Lipitor Cardiovascular",
            "category": created_categories["Cardiovascular"],
            "generic_name": "Atorvastatin",
            "manufacturer": "Viatris Pharma",
            "price": 32.00,
            "stock_quantity": 80,
            "requires_prescription": True,
            "expiry_date": datetime.date.today() + datetime.timedelta(days=600),
            "description": "HMG-CoA reductase inhibitor targeting hepatic cholesterol synthesizing mechanics to actively scale down LDL concentrations in blood tracking profiles."
        },
        {
            "name": "Neurobion Forte",
            "category": created_categories["Vitamins & Supplements"],
            "generic_name": "Vitamin B-Complex (B1/B6/B12)",
            "manufacturer": "Merck Group",
            "price": 9.99,
            "stock_quantity": 250,
            "requires_prescription": False,
            "expiry_date": datetime.date.today() + datetime.timedelta(days=150),
            "description": "High-potency neurotropic vitamin blend optimizing central nerve metabolism operations, cell structural restorations, and standard systemic stamina loops."
        },
        {
            "name": "Ibuprofen Target 400mg",
            "category": created_categories["Analgesics"],
            "generic_name": "Ibuprofen Soluble",
            "manufacturer": "Bayer Healthcare",
            "price": 6.40,
            "stock_quantity": 0, # Out of stock!
            "requires_prescription": False,
            "expiry_date": datetime.date.today() + datetime.timedelta(days=20),
            "description": "Non-steroidal anti-inflammatory drug (NSAID) deployed to temporarily inhibit COX enzymes, reducing local swelling and systemic inflammatory signals."
        },
        {
            "name": "Azithromycin 3-Day Dose",
            "category": created_categories["Antibiotics"],
            "generic_name": "Azithromycin Macrolide",
            "manufacturer": "Sandoz International",
            "price": 22.10,
            "stock_quantity": 15,
            "requires_prescription": True,
            "expiry_date": datetime.date.today() + datetime.timedelta(days=75), # Expiring soon!
            "description": "Macrolide antibiotic cluster targeting ribosomal protein synthesis functionalities inside intracellular pathogens to disrupt active growth vectors."
        }
    ]

    for med_item in medicines_list:
        Medicine.objects.create(**med_item)

    print("Success! Mock medical database entries successfully written and linked.")

if __name__ == "__main__":
    inject_mock_pharmacy_data()