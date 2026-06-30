import hashlib
from datetime import datetime
import pandas as pd


# -------------------------------------------------------
# Generate SHA-256 Hash
# -------------------------------------------------------

def generate_hash(document: str):

    return hashlib.sha256(
        document.encode("utf-8")
    ).hexdigest()


# -------------------------------------------------------
# Create Offer Document
# -------------------------------------------------------

def create_offer_document(row):

    document = f"""
Offer ID        : {row['ID']}
Business Unit   : {row['BU Region']}
FP              : {row['FP']}

Approved Date   : {row['Approved']}
On Hold Date    : {row['On hold']}
Sourcing Start  : {row['Sourcing start']}
Interview Start : {row['Interview start']}
Interview End   : {row['Interview end']}
Offer Date      : {row['Offered']}
Filled Date     : {row['Filled']}

Status          : {row['Status']}
"""

    return document.strip()


# -------------------------------------------------------
# Create Hash From Row
# -------------------------------------------------------

def create_offer_hash(row):

    document = create_offer_document(row)

    return generate_hash(document)


# -------------------------------------------------------
# Verify Offer
# -------------------------------------------------------

def verify_offer(stored_hash, document):

    current_hash = generate_hash(document)

    verified = stored_hash == current_hash

    return {

        "Verification":
            "Verified" if verified else "Tampered",

        "Tampered":
            not verified,

        "Current Hash":
            current_hash

    }


# -------------------------------------------------------
# Simulate Tampering
# -------------------------------------------------------

def simulate_tampering(row):

    tampered = create_offer_document(row)

    tampered = tampered.replace(

        "Filled Date",

        "Modified Filled Date"

    )

    tampered += "\n\n*** OFFER MODIFIED ***"

    return tampered


# -------------------------------------------------------
# Verification Status
# -------------------------------------------------------

def verification_status(row):

    if pd.notna(row["Filled"]):

        status = "Signed"

    elif pd.notna(row["Offered"]):

        status = "Pending Signature"

    else:

        status = "Offer Not Generated"

    return {

        "Signature Status":
            status,

        "Verification Time":
            datetime.now().strftime("%d-%b-%Y %H:%M"),

        "Hash Algorithm":
            "SHA-256"

    }


# -------------------------------------------------------
# Verification Report
# -------------------------------------------------------

def verification_report(row):

    document = create_offer_document(row)

    original_hash = generate_hash(document)

    result = verify_offer(

        original_hash,

        document

    )

    return {

        "Offer ID":
            row["ID"],

        "Business Unit":
            row["BU Region"],

        "Status":
            row["Status"],

        "Generated Hash":
            original_hash,

        "Current Hash":
            result["Current Hash"],

        "Verification Result":
            result["Verification"],

        "Timestamp":
            datetime.now().strftime("%d-%b-%Y %H:%M")

    }


# -------------------------------------------------------
# Batch Verification
# -------------------------------------------------------

def batch_verification(df):

    reports = []

    for _, row in df.iterrows():

        reports.append(

            verification_report(row)

        )

    return pd.DataFrame(reports)


# -------------------------------------------------------
# Success Rate
# -------------------------------------------------------

def verification_success_rate(df):

    total = len(df)

    if total == 0:

        return 0

    verified = df["Filled"].notna().sum()

    return round(

        (verified / total) * 100,

        2

    )