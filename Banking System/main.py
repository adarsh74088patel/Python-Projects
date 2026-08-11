# =========================== Banking System ===========================

import json
from datetime import datetime


# --------------------------- Load JSON Data ---------------------------

with open("bank_data.json", "r") as file:
    bank_data = json.load(file)

with open("Accounts.json", "r") as file:
    account_data = json.load(file)

with open("Transactions.json", "r") as file:
    transaction_data = json.load(file)

# --------------------------- Login Menu ------------------------------

print("================ Banking System ================")

print("1. Login As a Branch Manager")
print("2. Login As an Account Holder")
print("3. Login As an Admin")
print()

login_choose = int(input("Choose the option: "))


# =====================================================================
#                    BRANCH MANAGER LOGIN
# =====================================================================

if login_choose == 1:

    print()
    print("---------------- Branch Manager Login ----------------")

    branch_name = input("Enter Your Branch Name: ")

    branch_ifsc = input(
        "Enter Your Branch IFSC: "
    ).upper()

    branch_username = input(
        "Enter Your Username: "
    )

    branch_password = input(
        "Enter Your Password: "
    )


    # ---------------- Check Manager Credentials ----------------

    login_successful = False

    for manager in bank_data["branch_managers"]:

        if (
            manager["branch_name"].lower() == branch_name.lower()
            and manager["ifsc"] == branch_ifsc
            and manager["username"] == branch_username
            and manager["password"] == branch_password
        ):

            login_successful = True

            print()
            print("======================================")
            print("       Login Successful!")
            print("======================================")
            print(f"Welcome, {manager['username']}!")
            print(f"Branch : {manager['branch_name']}")
            print(f"IFSC   : {manager['ifsc']}")
            print("======================================")


            # =========================================================
            #                    MANAGER DASHBOARD
            # =========================================================

            while True:

                print()
                print("=============== Manager Dashboard ===============")

                print("1. Create Account")
                print("2. View Customer")
                print("3. Withdraw Cash")
                print("4. Deposit Cash")
                print("5. View Transaction")
                print("6. Logout")

                print()

                manager_choose = int(
                    input("Choose The Option: ")
                )


                # =====================================================
                #                    CREATE ACCOUNT
                # =====================================================

                if manager_choose == 1:

                    print()
                    print("--------------- Create Account ---------------")


                    # ---------------- Customer Details ----------------

                    customer_name = input(
                        "Enter Customer Name: "
                    )

                    date_of_birth = input(
                        "Enter Date of Birth (In DD/MM/YYYY): "
                    )

                    mobile = input(
                        "Enter Mobile Number: "
                    )

                    email = input(
                        "Enter Email: "
                    )


                    # =================================================
                    #       CHECK EMAIL / MOBILE ALREADY EXISTS
                    # =================================================

                    account_exists = False

                    for account in account_data["accounts"]:

                        if account["email"].lower() == email.lower():

                            account_exists = True
                            break

                        if account["mobile"] == mobile:

                            account_exists = True
                            break


                    # =================================================
                    #             ACCOUNT ALREADY EXISTS
                    # =================================================

                    if account_exists:

                        print()
                        print("======================================")
                        print("❌ Account Already Exists!")
                        print("Email or Mobile Number is already registered.")
                        print("======================================")


                    # =================================================
                    #                CREATE NEW ACCOUNT
                    # =================================================

                    else:

                        # Automatically generate account number
                        account_number = (
                            100000000
                            + account_data["total_customers"]
                            + 1
                        )

                        print()
                        print(
                            f"Generated Account Number: "
                            f"{account_number}"
                        )


                        # ---------------- More Details ----------------

                        address = input(
                            "Enter Address: "
                        )

                        account_type = input(
                            "Enter Account Type (Savings/Current): "
                        ).capitalize()

                        password = input(
                            "Create Account Password: "
                        )

                        initial_deposit = float(
                            input("Enter Initial Deposit: ")
                        )


                        # =============================================
                        #             CREATE ACCOUNT DATA
                        # =============================================

                        new_account = {

                            "account_number": account_number,

                            "name": customer_name,

                            "date_of_birth": date_of_birth,

                            "mobile": mobile,

                            "email": email,

                            "address": address,

                            "account_type": account_type,

                            "password": password,

                            "balance": initial_deposit,

                            "branch_ifsc": manager["ifsc"],

                            "status": "Active"
                        }


                        # Add account to accounts list
                        account_data["accounts"].append(
                            new_account
                        )


                        # Increase total customers
                        account_data["total_customers"] += 1


                        # =============================================
                        #              SAVE TO JSON FILE
                        # =============================================

                        with open("Accounts.json", "w") as file:

                            json.dump(
                                account_data,
                                file,
                                indent=4
                            )


                        # =============================================
                        #          ACCOUNT CREATED MESSAGE
                        # =============================================

                        print()
                        print("======================================")
                        print("     Account Created Successfully!")
                        print("======================================")

                        print(
                            f"Account Number : {account_number}"
                        )

                        print(
                            f"Customer Name  : {customer_name}"
                        )

                        print(
                            f"Account Type   : {account_type}"
                        )

                        print(
                            f"Initial Balance: ₹{initial_deposit}"
                        )

                        print(
                            f"Branch IFSC    : {manager['ifsc']}"
                        )

                        print("======================================")


                # =====================================================
                #                    VIEW CUSTOMER
                # =====================================================

                elif manager_choose == 2:

                    print()
                    print("--------------- Search Customers ---------------")

                    search_Account_no = int(input("Enter the Account no. Whose do you want to detials. : "))

                    search_password = input("Enter the password Whose Do you want to detials. : ")

                    for account in account_data["accounts"]:
                        if search_Account_no == account["account_number"] and search_password == account["password"] :

                            print("Account Found!")

                            print(
                                    f"""
                                    ========================================
                                            ACCOUNT DETAILS
                                    ========================================
                                    Account Number : {account["account_number"]}
                                    Name           : {account["name"]}
                                    Date of Birth  : {account["date_of_birth"]}
                                    Mobile         : {account["mobile"]}
                                    Email          : {account["email"]}
                                    Address        : {account["address"]}
                                    Account Type   : {account["account_type"]}
                                    Balance        : ₹{account["balance"]}
                                    Branch IFSC    : {account["branch_ifsc"]}
                                    Status         : {account["status"]}
                                    ========================================
                                    """
                                    )

                            break
                    else:
                        print()
                        print("Account Not Found !")



                # =====================================================
                #                    WITHDRAW
                # =====================================================

                elif manager_choose == 3:

                    print()
                    print("--------------- Withdraw Cash ---------------")

                    withdraw_account_no = int(input("Enter your Account No. "))
                    print()
                    withdraw_password = input("Enter The Account holder's password : ")

                    for account in account_data["accounts"]:
                        if withdraw_account_no == account["account_number"] and withdraw_password == account["password"] :

                            print("Account Founded Sucessfully!")

                            print(
                                    f"""
                                    ========================================
                                            ACCOUNT DETAILS
                                    ========================================
                                    Account Number : {account["account_number"]}
                                    Name           : {account["name"]}
                                    Mobile         : {account["mobile"]}
                                    Account Type   : {account["account_type"]}
                                    Balance        : ₹{account["balance"]}
                                    Branch IFSC    : {account["branch_ifsc"]}
                                    Status         : {account["status"]}
                                    ========================================
                                    """
                                    )

                            withdraw_amount = float(input("Enter the amount holder's want to withdraw : "))
                            print()

                            if(0 < withdraw_amount < account["balance"]):
                                account["balance"] -= withdraw_amount

                                # Save updated balance
                                with open("Accounts.json", "w") as file:
                                    json.dump(account_data,file,indent=4)



                                    # ========================= Creating Transection Hostory ===============

                                    now = datetime.now()

                                    transaction = {
                                        "account_number": account["account_number"],
                                        "name": account["name"],
                                        "transaction_type": "Withdraw",
                                        "amount": withdraw_amount,
                                        "remaining_amount": account["balance"],
                                        "date": now.strftime("%d/%m/%Y"),
                                        "time": now.strftime("%H:%M:%S")
                                    }

                                    transaction_data["transactions"].append(transaction)
                                    with open("Transactions.json", "w") as file:
                                        json.dump(transaction_data, file, indent=4)



                                print("WithDraw Sucessful ! ✅")

                                print(f"Remaining Balance: ₹{account['balance']}")


                                break

                            else:
                                print("Insuffecient Balance !")

                                break

                        else:
                            print("Account Not Found")



                # =====================================================
                #                    DEPOSIT
                # =====================================================

                # =====================================================
#                    DEPOSIT
# =====================================================

                elif manager_choose == 4:

                    print()
                    print("--------------- Deposit Cash ---------------")

                    deposit_account = int(
                        input("Enter the Customer's Account No. : ")
                    )

                    deposit_password = input(
                        "Enter the Password : "
                    )


                    # -------------------------------------------------
                    # Search Account
                    # -------------------------------------------------

                    for account in account_data["accounts"]:

                        if (
                            deposit_account == account["account_number"]
                            and deposit_password == account["password"]
                        ):

                            print()
                            print("Account Found Successfully! ✅")


                            # -------------------------------------------------
                            # Account Details
                            # -------------------------------------------------

                            print(
                                f"""
                                ========================================
                                        ACCOUNT DETAILS
                                ========================================
                                Account Number : {account["account_number"]}
                                Name           : {account["name"]}
                                Mobile         : {account["mobile"]}
                                Account Type   : {account["account_type"]}
                                Balance        : ₹{account["balance"]}
                                Branch IFSC    : {account["branch_ifsc"]}
                                Status         : {account["status"]}
                                ========================================
                                """
                            )


                            # -------------------------------------------------
                            # Deposit Amount
                            # -------------------------------------------------

                            deposit_amount = float(
                                input("Enter The Amount : ")
                            )


                            # Check amount
                            if deposit_amount <= 0:

                                print("❌ Invalid Deposit Amount!")

                                break


                            # -------------------------------------------------
                            # Update Balance
                            # -------------------------------------------------

                            account["balance"] += deposit_amount


                            # -------------------------------------------------
                            # Save Updated Balance
                            # -------------------------------------------------

                            with open("Accounts.json", "w") as file:

                                json.dump(
                                    account_data,
                                    file,
                                    indent=4
                                )


                            # -------------------------------------------------
                            # Create Transaction
                            # -------------------------------------------------

                            now = datetime.now()

                            transaction = {

                                "account_number": account["account_number"],

                                "name": account["name"],

                                "transaction_type": "Deposit",

                                "amount": deposit_amount,

                                "remaining_amount": account["balance"],

                                "date": now.strftime("%d/%m/%Y"),

                                "time": now.strftime("%H:%M:%S")
                            }


                            # -------------------------------------------------
                            # Add Transaction
                            # -------------------------------------------------

                            transaction_data["transactions"].append(
                                transaction
                            )


                            # -------------------------------------------------
                            # Save Transaction
                            # -------------------------------------------------

                            with open("Transactions.json", "w") as file:

                                json.dump(
                                    transaction_data,
                                    file,
                                    indent=4
                                )


                            print()
                            print("======================================")
                            print("Amount Deposit Successful! ✅")
                            print("======================================")
                            print(
                                f"Deposited Amount : ₹{deposit_amount}"
                            )
                            print(
                                f"New Balance      : ₹{account['balance']}"
                            )
                            print("======================================")


                            break


                    else:

                        print()
                        print("❌ Account Not Found!")



                # =====================================================
                #                    TRANSACTION
                # =====================================================

                elif manager_choose == 5:

                    print()
                    print("--------------- Transactions ---------------")

                    transaction_account = int(input("Enter your Account No. : "))

                    # Matching transactions store karne ke liye
                    account_transactions = []

                    for transaction in transaction_data["transactions"]:

                        if transaction_account == transaction["account_number"]:
                            account_transactions.append(transaction)

                    # Agar transaction mil gayi
                    if account_transactions:

                        # -----------------------------------------
                        # Account Details - Sirf Ek Baar
                        # -----------------------------------------

                        first_transaction = account_transactions[0]

                        print()
                        print("=" * 95)
                        print(f"Account Number : {first_transaction['account_number']}")
                        print(f"Name           : {first_transaction['name']}")
                        print("=" * 95)

                        # -----------------------------------------
                        # Table Header - Sirf Ek Baar
                        # -----------------------------------------

                        print(
                            f"{'Date':<15}"
                            f"{'Time':<12}"
                            f"{'Transaction Type':<20}"
                            f"{'Amount':<15}"
                            f"{'Balance':<15}"
                        )

                        print("-" * 95)

                        # -----------------------------------------
                        # Transactions
                        # -----------------------------------------

                        for transaction in account_transactions:

                            print(
                                f"{transaction['date']:<15}"
                                f"{transaction['time']:<12}"
                                f"{transaction['transaction_type']:<20}"
                                f"₹{transaction['amount']:<14}"
                                f"₹{transaction['remaining_amount']:<14}"
                            )

                        print("=" * 95)

                    # Agar koi transaction nahi mili
                    else:

                        print()
                        print("❌ No Transaction Found!")

                # =====================================================
                #                    LOGOUT
                # =====================================================

                elif manager_choose == 6:

                    print()
                    print("Logging out...")

                    print(
                        "Branch Manager Logout Successful."
                    )

                    break


                # =====================================================
                #                    INVALID OPTION
                # =====================================================

                else:

                    print()
                    print("❌ Invalid Option!")


            # Dashboard se logout hone ke baad
            # manager loop se bhi bahar aa jayenge

            break


    # ---------------- Invalid Manager Credentials ----------------

    if not login_successful:

        print()
        print("❌ Invalid Branch Manager Credentials!")


# =====================================================================
#                    ACCOUNT HOLDER
# =====================================================================

# =====================================================================
#                    ACCOUNT HOLDER
# =====================================================================

elif login_choose == 2:

    print()
    print("---------------- Account Holder Login ----------------")

    holder_login_account = int(input("Enter your Account no. : "))
    print()

    holder_login_password = input("Enter Password : ")
    print()

    login_successful = False

    for account in account_data["accounts"]:

        if (
            holder_login_account == account["account_number"]
            and holder_login_password == account["password"]
        ):

            login_successful = True

            print("Account Founded Successful!")
            print()

            # =========================================================
            #              ACCOUNT HOLDER DASHBOARD
            # =========================================================

            while True:

                print()
                print("=============== Account Holder Dashboard ===============")
                print()

                print("1. View My Account")
                print("2. Check Balance")
                print("3. Transaction History")
                print("4. Change Password")
                print("5. Update Profile")
                print("6. Logout")

                print()

                holder_choose = int(
                    input("Choose the option Do you want! : ")
                )

                # =====================================================
                #                 VIEW MY ACCOUNT
                # =====================================================

                if holder_choose == 1:

                    print(
                        f"""
                        ========================================================
                                            ACCOUNT DETAILS
                        ========================================================
                        Account Number : {account["account_number"]}
                        Name           : {account["name"]}
                        Mobile         : {account["mobile"]}
                        DOB            : {account["date_of_birth"]}
                        Email          : {account["email"]}
                        Address        : {account["address"]}
                        Account Type   : {account["account_type"]}
                        Balance        : ₹{account["balance"]}
                        Branch IFSC    : {account["branch_ifsc"]}
                        ========================================================
                        """
                    )

                # =====================================================
                #                 CHECK BALANCE
                # =====================================================

                elif holder_choose == 2:

                    print()
                    print("--------------- Check Balance ---------------")
                    print()
                    print(f"Account Number : {account['account_number']}")
                    print(f"Name           : {account['name']}")
                    print(f"Current Balance: ₹{account['balance']}")
                    print()

                # =====================================================
                #              TRANSACTION HISTORY
                # =====================================================

                elif holder_choose == 3:

                    print()
                    print("--------------- Transaction History ---------------")
                    print()

                    transaction_found = False

                    for transaction in transaction_data["transactions"]:

                        if (
                            transaction["account_number"]
                            == account["account_number"]
                        ):

                            if not transaction_found:

                                transaction_found = True

                                print("=" * 95)
                                print(
                                    f"Account Number : "
                                    f"{transaction['account_number']}"
                                )
                                print(
                                    f"Name           : "
                                    f"{transaction['name']}"
                                )
                                print("=" * 95)

                                print(
                                    f"{'Date':<15}"
                                    f"{'Time':<12}"
                                    f"{'Transaction Type':<20}"
                                    f"{'Amount':<15}"
                                    f"{'Balance':<15}"
                                )

                                print("-" * 95)

                            print(
                                f"{transaction['date']:<15}"
                                f"{transaction['time']:<12}"
                                f"{transaction['transaction_type']:<20}"
                                f"₹{transaction['amount']:<14}"
                                f"₹{transaction['remaining_amount']:<14}"
                            )

                    if not transaction_found:

                        print("❌ No Transaction Found!")

                # =====================================================
                #                 CHANGE PASSWORD
                # =====================================================

                elif holder_choose == 4:

                    print()
                    print("--------------- Change Password ---------------")

                    old_password = input("Enter Old Password : ")

                    if old_password == account["password"]:

                        new_password = input("Enter New Password : ")
                        confirm_password = input(
                            "Confirm New Password : "
                        )

                        if new_password == confirm_password:

                            account["password"] = new_password

                            with open("Accounts.json", "w") as file:
                                json.dump(
                                    account_data,
                                    file,
                                    indent=4
                                )

                            print()
                            print("✅ Password Changed Successfully!")

                        else:

                            print("❌ New Password Does Not Match!")

                    else:

                        print("❌ Old Password Incorrect!")

                # =====================================================
                #                 UPDATE PROFILE
                # =====================================================

                elif holder_choose == 5:

                    print()
                    print("--------------- Update Profile ---------------")

                    new_mobile = input(
                        "Enter New Mobile Number : "
                    )

                    new_email = input(
                        "Enter New Email : "
                    )

                    new_address = input(
                        "Enter New Address : "
                    )

                    account["mobile"] = new_mobile
                    account["email"] = new_email
                    account["address"] = new_address

                    with open("Accounts.json", "w") as file:

                        json.dump(
                            account_data,
                            file,
                            indent=4
                        )

                    print()
                    print("✅ Profile Updated Successfully!")

                # =====================================================
                #                       LOGOUT
                # =====================================================

                elif holder_choose == 6:

                    print()
                    print("Logging out...")
                    print("Account Holder Logout Successful.")
                    print()

                    break

                # =====================================================
                #                  INVALID OPTION
                # =====================================================

                else:

                    print()
                    print("❌ Invalid Option!")

            # Account mil gaya, isliye accounts loop se bahar
            break

    # ================================================================
    #                 LOGIN FAILED
    # ================================================================

    if not login_successful:

        print()
        print("❌ Invalid Account Number or Password!")

# =====================================================================
#                         ADMIN
# =====================================================================

elif login_choose == 3:

    print()
    print("---------------- Admin Login ----------------")

    admin_login_username = input("Enter Your User name : ")
    admin_login_password = input("Enter your password : ")

    admin_login = False

    for admin in bank_data["admins"]:

        if(admin["username"].lower() == admin_login_username.lower() and admin["password"] == admin_login_password):

            login_successful = True


            print()

            print("===========================================")

            print(f"welcome, {admin['username']}!")

            print("===========================================")

            print()

            # =========================================================
            #                   Admin Dashboard
            # =========================================================

            while True:

                print()

                print("=========================Admin Dashboard =======================")
                print()

                print("1. DashBoard")
                print("2. Customer Managment")
                print("3. Branch Managment")
                print("4. Transections")
                print("5. Logout")
                print()

                admin_choose = int(input("Choose the option : "))
                print()




                #=================================================================
                #                          Admin Dashboard
                #=================================================================



                if (admin_choose == 1):

                    while True:

                        print("1. Total Customers")
                        print("2. Total Branches")
                        print("3. Total Deposite")
                        print("4. Total Withdrawl")
                        print("5. Recent Transection")
                        print("6. Back")

                        print()

                        admin_dashboard_choose = int(input("Choose the option : "))
                        print()


                        #-----------------------------------------------------------
                        #               Total Customers
                        #-----------------------------------------------------------


                        if(admin_dashboard_choose == 1):

                            print("================================================")

                            print(f"Total customers = {account_data['total_customers']}")

                            print("================================================")

                        #--------------------------------------------------------------
                        #              Total Branches
                        #--------------------------------------------------------------


                        elif(admin_dashboard_choose == 2):

                            print("=================================================")

                            print(f"Total Branches = {len(bank_data['branch_managers'])}")

                            print("==================================================")

                        #---------------------------------------------------------------
                        #                   Total Deposite
                        #---------------------------------------------------------------


                        elif(admin_dashboard_choose == 3):

                            admin_deposit_account_no = int(input("Enter Account Number: "))

                            print("==================================================")

                            total_deposit = 0

                            for transaction in transaction_data["transactions"]:

                                if transaction["account_number"] == admin_deposit_account_no and transaction["transaction_type"] == "Deposit" :

                                    total_deposit += transaction["amount"]


                            print(f"Total Deposit = ₹{total_deposit}")

                            print("==================================================")


                        #-------------------------------------------------------------------
                        #               Total Withdraw
                        #-------------------------------------------------------------------

                        elif(admin_dashboard_choose == 4):
                            admin_withdraw_account_no = int(input("Enter The Account No. : "))

                            total_withdraw = 0

                            for transaction in transaction_data["transactions"]:
                                if transaction["account_number"] == admin_withdraw_account_no and transaction["transaction_type"] =="Withdraw":

                                    total_withdraw += transaction["amount"]

                            print("==================================================")

                            print(f"Total Withdraw = ₹{total_withdraw}")

                            print("==================================================")

                        elif(admin_dashboard_choose == 5):

                            admin_recent_account_no = int(input("Enter the account No. : "))

                            account_transactions = []

                            for transaction in transaction_data["transactions"]:

                                if transaction["account_number"] == admin_recent_account_no:
                                    account_transactions.append(transaction)

                                    if account_transactions:
                                        recent_transaction = account_transactions[-1]

                            print("==================================================")

                            print(
                                f"""
                                Transaction Type   =    {recent_transaction["transaction_type"]}
                                Transaction Amount =    {recent_transaction["amount"]}
                                Transaction Date   =    {recent_transaction["date"]}
                                Transaction Time   =    {recent_transaction["time"]}
                                Remaining Amount   =    {recent_transaction["remaining_amount"]}
                                """
                            )

                        elif(admin_dashboard_choose == 6):
                            break

                #========================================================================
                #                          Customer Managment
                #========================================================================


                elif(admin_choose == 2):

                    while True:


                        print("==================================================")
                        print(f"                Customer Managment               ")
                        print("==================================================")
                        print()

                        print("1. View All Customers")
                        print("2. Search Customer")
                        print("3. Update Customer")
                        print("4. Activate Account")
                        print("5. Deactivate Account")
                        print("6. Delete Customer")
                        print("7. Back")


                        admin_customer_mangment_choose = int(input("Choose the option : "))

                        # -------------------------------------------------------------------
                        #                        View All Customers
                        # -------------------------------------------------------------------

                        if(admin_customer_mangment_choose == 1):

                            print("==================================================")
                            print(f"               View All Customer                 ")
                            print("==================================================")

                            print()


                            print(
                                f"{'Account No.':<15}"
                                f"{'Name':<18}"
                                f"{'Account Type':<20}"
                                f"{'Balance':<15}"
                                f"{'Status':<15}"
                            )
                        
                            print("-" * 95)

                            for account in account_data["accounts"]:
                        
                                print(
                                    f"{account['account_number']:<15}"
                                    f"{account['name']:<18}"
                                    f"{account['account_type']:<20}"
                                    f"₹{account['balance']:<14}"
                                    f"{account['status']:<14}"
                                )

                        elif(admin_customer_mangment_choose == 2):

                            print("===================================================")
                            print(f"                Search Customer                   ")
                            print("===================================================")
                            print()

                            admin_customer_managment_search_account = int(input("Enter The Account No. : "))

                            for account in account_data["accounts"]:
                                if admin_customer_managment_search_account == account["account_number"]:

                                    print(
                                        f""" 
                                            Account Number      =      {account["account_number"]}
                                            Name                =      {account["name"]}
                                            DOB                 =      {account["date_of_birth"]}
                                            Mobile No.          =      {account["mobile"]}
                                            Email               =      {account["email"]}
                                            Adress              =      {account["address"]}
                                            Account Type        =      {account["account_type"]}
                                            Balance             =      {account["balance"]}
                                            Branch IFSC         =      {account["branch_ifsc"]}
                                            Status              =      {account["status"]}
                                        """)

                        elif(admin_customer_mangment_choose == 3):

                            print("===================================================")
                            print(f"                Update Customer                   ")
                            print("===================================================")

                            print()

                            admin_update_customer_account = int(input("Enter the Account No. : "))

                            for account in account_data["accounts"]:
                                if admin_update_customer_account == account["account_number"]:

                            

                                    print()
                                    print("What do you want to change :")
                                    print()
                                    print("1. name")
                                    print("2. DOB")
                                    print("3. Mobile no.")
                                    print("4. Email")
                                    print("5. Address")
                                    print("6. Password")

                                    admin_update_customer_choose = int(input("Choose the option : "))

                                    if(admin_update_customer_choose == 1):
                                        admin_update_customer_new_name = input(f"Enter the new Name, (Old name is {account["name"]}) : ")

                                        account["name"] = admin_update_customer_new_name

                                        with open("Accounts.json", "w") as file:
                                        
                                            json.dump(account_data,file,indent=4)


                                        print("================================================")
                                        print(f"         Account Updated Sucessfully ✅        ")
                                        print("================================================")

                                    elif(admin_update_customer_choose == 2):
                                        admin_update_customer_new_DOB = int(input(f"Enter the new age in DD/MM/YYYY Format (old age is {account["date_of_birth"]})"))

                                        account["date_of_birth"] = admin_update_customer_new_DOB

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"        Account Updated Sucessfully ✅        ")
                                        print("================================================")

                                    elif(admin_update_customer_choose == 3):
                                        admin_update_customer_new_mobile = int(input(f"Enter Your New Mobile No. (old Number is {account["mobile"]})"))

                                        account["mobile"] = admin_update_customer_new_mobile

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"        Account Updated Sucessfully ✅        ")
                                        print("================================================")

                                    elif(admin_update_customer_choose ==4):
                                        admin_update_customer_new_email = input(f"Enter you new Email ID. (old id id {account["email"]})")

                                        account["email"] = admin_update_customer_new_email

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"        Account Updated Sucessfully ✅        ")
                                        print("================================================")

                                    elif(admin_update_customer_choose == 5):
                                        admin_update_customer_new_address = input(f"Enter You new Address. (Old address is {account["address"]})")

                                        account["address"] = admin_update_customer_new_address

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"        Account Updated Sucessfully ✅        ")
                                        print("================================================")

                                    elif(admin_update_customer_choose == 6):
                                        admin_update_customer_new_password = input("Enter You new password : ")

                                        account["password"] = admin_update_customer_new_password

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"        Account Updated Sucessfully ✅        ")
                                        print("================================================")
                        
                        # ================================================================
                        #               Activate , The deactivated account
                        # =================================================================


                        elif(admin_customer_mangment_choose == 4):
                            print("===================================================")
                            print(f"                Activate Account                  ")
                            print("===================================================")

                            admin_activate_acount = int(input("Enter the Account No. : "))
                            Account_found = False

                            for account in account_data["accounts"]:
                                if admin_activate_acount == account["account_number"]:

                                    Account_found = True

                                    if account["status"] == "DeActive":
                                        print()
                                        print("Account Found")
                                        print()

                                        account["status"] = "Active"

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"       Account Activated Sucessful ✅         ")
                                        print("================================================")

                                    elif account["status"] == "Active":

                                        print()
                                        print("===================================================")
                                        print(f"             Account Already Activated            ")
                                        print("===================================================")

                                    break

                                if not Account_found:

                                    print()
                                    print("===================================================")
                                    print(f"                  Account Not Found               ")
                                    print("===================================================")
                        elif(admin_customer_mangment_choose == 5):
                            print("===================================================")
                            print(f"                deactivate Account                ")
                            print("===================================================")

                            Account_found = False
                            
                            admin_deactivate_acount = int(input("Enter the Account No. : "))


                            for account in account_data["accounts"]:
                                if admin_activate_acount == account["account_number"]:

                                    Account_found = True

                                    if account["status"] == "Active":
                                        print()
                                        print("Account Found")
                                        print()

                                        account["status"] = "DeActive"

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                        print("================================================")
                                        print(f"      Account DeActivated Sucessful ✅        ")
                                        print("================================================")

                        elif(admin_customer_mangment_choose == 6):

                            print("================================================")
                            print(f"               Delete Customer                 ")
                            print("================================================")

                            admin_customer_managment_delete = int(input("Enter the account No. "))
                            for account in account_data["accounts"]:
                                if admin_customer_managment_delete == account["account_number"]:

                                    print()
                                    print("Account Fonded")
                                    print()

                                    delete_account_sure = input("Are you Sure to delete your account(Y/N)").lower()

                                    if(delete_account_sure == "y"):

                                        account_data = account.remove()

                                        with open("Accounts.json", "w") as file:
                                            json.dump(account_data,file,indent=4)

                                    elif(delete_account_sure == "n"):
                                        print()
                                        print("Abort deleting!")

                        elif(admin_customer_mangment_choose == 6):

                            break
     

                        else:
                            print("Account Not Found!")


                elif(admin_choose == 3):
                        print("================================================")
                        print(f"               Branch Managment                ")
                        print("================================================")

                        print("1. Add Branch")
                        print("2. Remove Branch")
                        print("3.Edit Branch")

                        admin_branch_managment_choose = int(input("Choose the Option"))

                        if(admin_branch_managment_choose == 1):
                            print("================================================")
                            print(f"                 Add new Branch                ")
                            print("================================================")

                            add_branch_name = input("Enter The branch name :  ")


                            while True:

                                add_branch_username = input("Enter the branch Username : ")

                                username_exists = False

                                for branch in bank_data["branch_managers"]:
                                    if branch["username"].lower() == add_branch_username.lower():
                                        username_exists = True
                                        break

                                if username_exists:
                                    print("Username already exists!")
                                    print("Please enter another username.")

                                else:
                                    break



                                    

                            add_branch_password = input("Enter The password of you new branch : ")

                            new_branch = {}

                            new_branch["branch_name"] = add_branch_name

                            recent_ifsce = bank_data["branch_managers"][-1]["ifsc"]

                            ifsc_num = int(recent_ifsce[5:])

                            ifsc_num += 1

                            new_ifsc = "BANK" + str(ifsc_num).zfill(4)


                            new_branch["ifsc"] = new_ifsc
                            new_branch["username"] = add_branch_username
                            new_branch["password"] = add_branch_password

                            

                            bank_data["branch_managers"].append(new_branch)

                            with open("bank_data.json", "w") as file:
                                json.dump(bank_data, file, indent=4)

                            print("================================================")
                            print(f"            Branch Added Sucessful ✅          ")
                            print("================================================")



                        elif(admin_branch_managment_choose == 2):

                            print("================================================")
                            print(f"                  Delete Branch                ")
                            print("================================================")

                            admin_branch_delete = input("Enter the IFSC  code. DO you wnat to delete : ").upper()

                            for branch in bank_data["branch_managers"]:
                                if admin_branch_delete == branch["ifsc"]:

                                    print("Account Found")

                                    print()
                                    delete_branch_sure = input("Are you sure? to delete the branch (Y/N) : ").lower()
                                    if(delete_branch_sure == "y"):
                                        bank_data["branch_managers"].remove(branch)

                                        with open("bank_data.json", "w") as file:
                                            json.dump(bank_data, file, indent=4)

                                    print("================================================")
                                    print(f"          Branch Deleted sucessful ✅          ")
                                    print("================================================")


                        elif(admin_branch_managment_choose ==3):

                            print("================================================")
                            print(f"                  edit   Branch                ")
                            print("================================================")

                            admin_branch_edit = input("Enter the IFSC code, do you want to Edit : ")

                            for branch in bank_data["branch_managers"]:
                                if (branch["ifsc"] == admin_branch_edit):

                                    print()
                                    print("what do you want to edit : ")
                                    print()
                                    print("1. Branch Name")
                                    print("2. User name")
                                    print("3. password")
                                    print()

                                    admin_branch_edit_choose = int(input("Choose the option : "))
                                    print()

                                    if(admin_branch_edit_choose == 1):
                                        
                                        print("------------------------ Edit Branch name ---------------------")
                                        print()
                                        admin_branch_edit_new_name = input(f"Enter the new branch name. old is {branch["branch_name"]} : ")
                                        print()
                                        admin_branch_edit_sure = input("Aye you sure ? to edit you branch name.(Y/N) : ")

                                        if(admin_branch_edit_sure == "y"):
                                            branch["branch_name"] = admin_branch_edit_new_name

                                            with open("bank_data.json", "w") as file:
                                                json.dump(bank_data, file, indent=4)



                                            print("===================================================")
                                            print(f"          Branch Name Edited Sucessfully           ")
                                            print("===================================================")

                                        else:
                                            print("===================================================")
                                            print(f"               Abort editing name                 ")
                                            print("===================================================")

                                    elif(admin_branch_edit_choose == 2):

                                            print("------------------Edit Branch User Name ------------------")
                                            print()
                                            while True:
                                                admin_branch_edit_new_username = input(f"Enter the new user name. old is {branch["username"]}")
                                                print()

                                                username_exists = False

                                                for existing_branch in bank_data["branch_managers"]:
                                                    if existing_branch["username"].lower() == admin_branch_edit_new_username.lower() and existing_branch is not branch :
                                                        username_exists = True

                                                if username_exists:
                                                    print("Username already exists!")
                                                    print("Please enter another username.")

                                                else:
                                                    break

                                            branch["username"] = admin_branch_edit_new_username

                                            with open("bank_data.json", "w") as file:
                                                json.dump(bank_data, file, indent=4)

                                            print("==============================================================")
                                            print(f"                Username updated sucessfully                 ")
                                            print("==============================================================")

                                    elif(admin_branch_edit_choose == 3):

                                        print("------------------Edit Branch Password ------------------")

                                        admin_branch_edit_new_password = input("Enter you new password : ")


                                        branch["password"] = admin_branch_edit_new_password

                                        with open("bank_data.json", "w") as file:
                                            json.dump(bank_data, file, indent=4)

                                        print("==============================================================")
                                        print(f"                Password updated sucessfully                 ")
                                        print("==============================================================")

                                    else:
                                        print("===================================================")
                                        print(f"            Abort Editing the user name            ")
                                        print("===================================================")

                                else:
                                    print("===================================================")
                                    print(f"          please enter the valid input            ")
                                    print("===================================================")

                            # else:
                            #     print("===================================================")
                            #     print(f"            Account Not Found                     ")
                            #     print(f"            plese ENter correct IFSC              ")
                            #     print("===================================================")



                elif(admin_choose == 4):
                    print()
                    print("===================================================")
                    print(f"                 Transection                      ")
                    print("===================================================")

                    admin_branch_transection_account = int(input("Enter your account no. : "))

                    account_transactions = []
                    for transaction in transaction_data["transactions"]:
                         if transaction["account_number"] == admin_branch_transection_account:
                             account_transactions.append(transaction)

                    if account_transactions:
                        first_transaction = account_transactions[0]

                        print()
                        print("=" * 95)
                        print(f"Account Number : {first_transaction['account_number']}")
                        print(f"Name           : {first_transaction['name']}")
                        print("=" * 95)

                        print(
                            f"{'Date':<15}"
                            f"{'Time':<12}"
                            f"{'Transaction Type':<20}"
                            f"{'Amount':<15}"
                            f"{'Balance':<15}"
                        )

                        print("-" * 95)

                        for transaction in account_transactions:
                            print(
                                f"{transaction['date']:<15}"
                                f"{transaction['time']:<12}"
                                f"{transaction['transaction_type']:<20}"
                                f"₹{transaction['amount']:<14}"
                                f"₹{transaction['remaining_amount']:<14}"
                            )

                        print("=" * 95)

                    else:
                        print()
                        print("===================================================")
                        print("              No Transaction Found!")
                        print("===================================================")

                    

                elif(admin_choose ==5):

                    break

                else:
                    print("=================================================")
                    print(f"         Enter the valid number")
                    print("=================================================")


        else:
            print("===================== Your Username or Password is wrong plese enter the right username of password ====================")



# =====================================================================
#                    INVALID OPTION
# =====================================================================

else:

    print()
    print("❌ Invalid Option!")