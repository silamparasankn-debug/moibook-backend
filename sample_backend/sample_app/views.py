from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils.text import slugify

from .models import *
from .utility import success_response, error_response
from .validators import validate_employee, validate_member
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count
# Employee API
class EmployeeAPI(APIView):
    # GET - Retrieve all employees
    def get(self, request):

        employees = Employee.objects.all()

        data = []

        for employee in employees:

            data.append({
                "id": employee.id,
                "name": employee.name,
                "email": employee.email,
                "department": employee.department,
                "salary": str(employee.salary)
            })

        return success_response(
            "Employees fetched successfully",
            data,
            200
        )


    # POST - Create employee
    def post(self, request):

        body = request.data

        errors = validate_employee(body)

        if errors:
            return error_response(
                "Validation failed",
                errors,
                400
            )

        employee = Employee.objects.create(
            name=body["name"],
            email=body["email"],
            department=body["department"],
            salary=body["salary"]
        )

        data = {
            "id": employee.id,
            "name": employee.name,
            "email": employee.email,
            "department": employee.department,
            "salary": str(employee.salary)
        }

        return success_response(
            "Employee created successfully",
            data,
            201
        )


    # PUT - Full update
    def put(self, request, pk):

        try:
            employee = Employee.objects.get(pk=pk)

        except Employee.DoesNotExist:

            return error_response(
                "Employee not found",
                status_code=404
            )

        body = request.data

        errors = validate_employee(body)

        if errors:
            return error_response(
                "Validation failed",
                errors,
                400
            )

        employee.name = body["name"]
        employee.email = body["email"]
        employee.department = body["department"]
        employee.salary = body["salary"]

        employee.save()

        return success_response(
            "Employee updated successfully",
            {"id": employee.id}
        )


    # PATCH - Partial update
    def patch(self, request, pk):

        try:
            employee = Employee.objects.get(pk=pk)

        except Employee.DoesNotExist:

            return error_response(
                "Employee not found",
                status_code=404
            )

        body = request.data

        allowed_fields = [
            "name",
            "email",
            "department",
            "salary"
        ]

        for field, value in body.items():

            if field not in allowed_fields:
                return error_response(
                    f"Invalid field: {field}",
                    status_code=400
                )

            setattr(employee, field, value)

        errors = validate_employee(body, is_update=True)

        if errors:
            return error_response(
                "Validation failed",
                errors,
                400
            )

        employee.save()

        return success_response(
            "Employee partially updated successfully",
            {"id": employee.id}
        )


    # DELETE - Delete employee
    def delete(self, request, pk):

        try:
            employee = Employee.objects.get(pk=pk)

        except Employee.DoesNotExist:

            return error_response(
                "Employee not found",
                status_code=404
            )

        employee.delete()

        return success_response(
            "Employee deleted successfully"
        )


# New Member API
class NewMemberAPI(APIView):
    # GET - Retrieve all members
    def get(self, request):
        get_members = NewMember.objects.all()
        data = []
        for member in get_members:
            data.append({
                "id": member.id,
                "name": member.name,
                "phonenumber": member.phonenumber,
                "relationship_name": member.relationship_name,
                "relation": member.relation,
                "created_at": member.created_at,
                "updated_at": member.updated_at
            })
        return success_response("Members fetched successfully",data,200)

    # POST - Create member
    def post(self, request):
        # Put empty data for response
        data = {}

        # Get data from request
        name = request.data.get("name")
        phonenumber = request.data.get("phonenumber")
        relationship_name = request.data.get("relationship_name")
        relation = request.data.get("relation")
        # Check if some fields are required
        if not name or not phonenumber or not relationship_name or not relation:
            return error_response("Name, phone, relationship_name and relation fields are required", status_code=400)
        
        # Create member object
        member_obj = NewMember.objects.create(
            name=name,
            phonenumber=phonenumber,
            relationship_name=relationship_name,
            relation=relation
        )

        # Put data in response
        data = {
            "id": member_obj.id,
            "name": member_obj.name,
            "phonenumber": member_obj.phonenumber,
            "relationship_name": member_obj.relationship_name,
            "relation": member_obj.relation,
            "created_at": member_obj.created_at,
            "updated_at": member_obj.updated_at
        }

        return success_response("Member created successfully", data,201)

    # PUT - Full update
    def put(self, request, pk):
        try:
            member = NewMember.objects.get(pk=pk)
        except NewMember.DoesNotExist:
            return error_response("Member not found", status_code=404)
        body = request.data
        errors = validate_member(body)
        if errors:
            return error_response("Validation failed", errors, status_code=400)
        member.name = body["name"]
        member.phonenumber = body["phonenumber"]
        member.relationship_name = body["relationship_name"]
        member.relation = body["relation"]
        member.save()
        data = {
            "id": member.id,
            "name": member.name,
            "phonenumber": member.phonenumber,
            "relationship_name": member.relationship_name,
            "relation": member.relation,
            "created_at": member.created_at,
            "updated_at": member.updated_at
        }
        return success_response("Member updated successfully", data, status_code=200)

    # Delete Member
    def delete(self, request, pk):
        try:
            member = NewMember.objects.get(pk=pk)
        except NewMember.DoesNotExist:
            return error_response("Member not found", status_code=404)
        member.delete()
        return success_response("Member deleted successfully", status_code=200)


# Function Event API
class FunctionEventAPI(APIView):
    # GET - Retrieve all function events
    def get(self, request):
        get_function_events = FunctionEvent.objects.all()
        data = []
        for function_event in get_function_events:
            data.append({
                "id": function_event.id,
                "event_name": function_event.event_name,
                "created_at": function_event.created_at,
                "updated_at": function_event.updated_at
            })
        return success_response("Function events fetched successfully", data, status_code=200)

    # POST - Create function event
    def post(self, request):
        # Put empty data for response
        data = {}

        # Get data from request
        event_name = request.data.get("event_name")
        # Check if some fields are required
        if not event_name:
            return error_response("Event name field is required", status_code=400)
        
        # Create function event object
        function_event_obj = FunctionEvent.objects.create(
            event_name=event_name
        )
        
        # Put data in response
        data = {
            "id": function_event_obj.id,
            "event_name": function_event_obj.event_name,
            "created_at": function_event_obj.created_at,
            "updated_at": function_event_obj.updated_at
        }
        return success_response("Function event created successfully", data, status_code=201)
    
    # PUT - Full update
    def put(self, request, pk):
        try:
            function_event = FunctionEvent.objects.get(pk=pk)
        except FunctionEvent.DoesNotExist:
            return error_response("Function event not found", status_code=404)
        body = request.data
        # errors = validate_function_event(body)
        # if errors:
        #     return error_response("Validation failed", errors, status_code=400)
        function_event.event_name = body["event_name"]
        function_event.save()
        data = {
            "id": function_event.id,
            "event_name": function_event.event_name,
            "created_at": function_event.created_at,
            "updated_at": function_event.updated_at
        }
        return success_response("Function event updated successfully", data, status_code=200)

    # Delete Function Event
    def delete(self, request, pk):
        try:
            function_event = FunctionEvent.objects.get(pk=pk)
        except FunctionEvent.DoesNotExist:
            return error_response("Function event not found", status_code=404)
        function_event.delete()
        return success_response("Function event deleted successfully", status_code=200)


# Moi Transaction API
class MoiTransactionAPI(APIView):
    # Get all transactions
    def get(self, request):
        get_transaction = MoiTransaction.objects.all()
        data = []
        for get_data in get_transaction:
            data.append({
                "id": get_data.id,
                "member": get_data.member.name,
                "function": get_data.function.event_name,
                "transaction_type": get_data.transaction_type,
                "amount": get_data.amount,
                "payment_method": get_data.payment_method,
                "place": get_data.place,
                "function_date": get_data.function_date,
                "updated_at": get_data.updated_at
            })

        return success_response("Data fetched", data, 200)
    
    def post(self, request):
        data = {}

        # Get data from user request
        member_name = NewMember.objects.get(name=request.data.get("member"))
        function_name = FunctionEvent.objects.get(event_name=request.data.get("function"))
        # try:
        #     member_name = NewMember.objects.get(
        #         name=request.data.get("member")
        #     )
        #     function_name = FunctionEvent.objects.get(
        #         event_name=request.data.get("function")
        #     )

        # except NewMember.DoesNotExist:
        #     return error_response("Member does not exist")

        # except FunctionEvent.DoesNotExist:
        #     return error_response("Function does not exist")
            
        transaction_type = request.data.get("transaction_type")
        amount = request.data.get("amount")
        payment_method = request.data.get("payment_method")
        place = request.data.get("place")
        function_date = request.data.get("function_date")

        if not member_name or not function_name or not transaction_type or not amount or not payment_method or not place or not function_date:
            return error_response("All fields are required")
        # Create transaction

        create_transaction = MoiTransaction.objects.create(
            member = member_name,
            function = function_name,
            transaction_type = transaction_type,
            amount = amount,
            payment_method = payment_method,
            place = place,
            function_date = function_date,
        )
                # Put data in response
        data = {
            "id": create_transaction.id,
            "member": create_transaction.member.name,
            "function": create_transaction.function.event_name,
            "transaction_type": create_transaction.transaction_type,
            "amount": create_transaction.amount,
            "payment_method": create_transaction.payment_method,
            "place": create_transaction.place,            
            "function_date": create_transaction.function_date,
            "updated_at": create_transaction.updated_at
        }

        return success_response("Data created successfully", data,201)


    # Put Transaction
    def put(self, request, pk):
        try:
            transaction = MoiTransaction.objects.get(pk=pk)
        except MoiTransaction.DoesNotExist:
            return error_response("Transaction not found", status_code=404)

        body = request.data
        member_name = body.get("member")
        function_name = body.get("function")
        transaction_type = body.get("transaction_type")
        amount = body.get("amount")
        payment_method = body.get("payment_method")
        place = body.get("place")
        function_date = body.get("function_date")

        if not all([
            member_name,
            function_name,
            transaction_type,
            amount,
            payment_method,
            place,
            function_date,
        ]):
            return error_response("All fields are required")

        try:
            member = NewMember.objects.get(name=member_name)
            function_event = FunctionEvent.objects.get(event_name=function_name)
        except NewMember.DoesNotExist:
            return error_response("Member does not exist", status_code=404)
        except FunctionEvent.DoesNotExist:
            return error_response("Function does not exist", status_code=404)

        transaction.member = member
        transaction.function = function_event
        transaction.transaction_type = transaction_type
        transaction.amount = amount
        transaction.payment_method = payment_method
        transaction.place = place
        transaction.function_date = function_date
        transaction.save()

        data = {
            "id": transaction.id,
            "member": transaction.member.name,
            "function": transaction.function.event_name,
            "transaction_type": transaction.transaction_type,
            "amount": transaction.amount,
            "payment_method": transaction.payment_method,
            "place": transaction.place,
            "function_date": transaction.function_date,
            "updated_at": transaction.updated_at
        }
        return success_response("Transaction updated", data, status_code=200)

    # Delete Transaction
    def delete(self, request, pk):
        try:
            transaction = MoiTransaction.objects.get(pk=pk)
        except MoiTransaction.DoesNotExist:
            return error_response("Transaction not found", status_code=404)
        transaction.delete()
        return success_response("Transaction deleted", status_code=200)


# Moi Transaction Filter API
class MoiTransactionFilterAPI(APIView):
    # Get all transactions
    def get(self, request):
        transaction_type = request.query_params.get("transaction_type")
        name = request.query_params.get("name")
        function = request.query_params.get("function")

        query_set = MoiTransaction.objects.select_related("member", "function").all()

        # Apply only if provided (none are required)
        if transaction_type:
            query_set = query_set.filter(transaction_type=transaction_type)
        if name:
            query_set = query_set.filter(member__name__iexact=name.strip())
        if function:
            query_set = query_set.filter(function__event_name__iexact=function.strip())

        # Get total count of transactions
        total_count = query_set.count()

        data = []
        for get_data in query_set:
            data.append({
                "id": get_data.id,
                "member": get_data.member.name,
                "function": get_data.function.event_name,
                "transaction_type": get_data.transaction_type,
                "amount": get_data.amount,
                "payment_method": get_data.payment_method,
                "place": get_data.place,
                "function_date": get_data.function_date,
                "updated_at": get_data.updated_at,
            })
        return success_response("Data fetched", data, status_code=200, total_count=total_count)

# Filter User API
class FilterUserAPI(APIView):
    def get(self, request):

        member_id = request.query_params.get("member_id")
        name = request.query_params.get("name")
        slug = request.query_params.get("slug")

        member = None
        if member_id:
            member = NewMember.objects.filter(pk=member_id).first()
        elif name:
            member = NewMember.objects.filter(name__iexact=name.strip()).first()
        elif slug:
            for item in NewMember.objects.all():
                if slugify(item.name or "") == slug.strip().lower():
                    member = item
                    break

        if not member:
            return error_response("Member not found", status_code=404)

        query_set = MoiTransaction.objects.filter(member=member).select_related(
            "member", "function"
        )

        data = []
        for get_data in query_set:
            data.append({
                "id": get_data.id,
                "member": get_data.member.name,
                "function": get_data.function.event_name,
                "transaction_type": get_data.transaction_type,
                "amount": get_data.amount,
                "payment_method": get_data.payment_method,
                "place": get_data.place,
                "function_date": get_data.function_date,
                "updated_at": get_data.updated_at,
            })

        # Calculate totals using stored choice values: RECEIVED / GIVEN
        total_received = (
            query_set.filter(transaction_type="RECEIVED")
            .aggregate(total_amount=Sum("amount"))["total_amount"]
            or 0
        )
        total_given = (
            query_set.filter(transaction_type="GIVEN")
            .aggregate(total_amount=Sum("amount"))["total_amount"]
            or 0
        )

        total_amount = {
            "total_received": total_received,
            "total_given": total_given,
        }

        member_data = {
            "id": member.id,
            "name": member.name,
            "slug": slugify(member.name or ""),
            "phonenumber": member.phonenumber,
            "relationship_name": member.relationship_name,
            "relation": member.relation,
        }

        return success_response(
            "Data fetched",
            data,
            status_code=200,
            total_amount=total_amount,
            member=member_data,
            total_count=len(data),
        )

# Get My Transaction Based Filter API
class GetMyTransactionBasedFilterAPI(APIView):
    def get(self, request):
        event_name = request.query_params.get("event_name")
        member_name = request.query_params.get("member_name")
        function_date = request.query_params.get("function_date")
        year = request.query_params.get("year")

        get_transactions = MoiTransaction.objects.filter(
            transaction_type="GIVEN"
        ).select_related("member", "function")

        if event_name:
            get_transactions = get_transactions.filter(
                function__event_name__iexact=event_name.strip()
            )
        if member_name:
            get_transactions = get_transactions.filter(
                member__name__iexact=member_name.strip()
            )
        if function_date:
            # function_date is a DateField — exact day match (YYYY-MM-DD)
            get_transactions = get_transactions.filter(
                function_date=function_date.strip()
            )
        if year:
            get_transactions = get_transactions.filter(
                function_date__year=year.strip()
            )

        data = []
        for get_data in get_transactions:
            data.append({
                "id": get_data.id,
                "member": get_data.member.name,
                "function": get_data.function.event_name,
                "transaction_type": get_data.transaction_type,
                "amount": get_data.amount,
                "payment_method": get_data.payment_method,
                "place": get_data.place,
                "function_date": get_data.function_date,
                "updated_at": get_data.updated_at,
            })

        total_amount = (
            get_transactions.aggregate(total_amount=Sum("amount"))["total_amount"]
            or 0
        )
        total_members = (
            get_transactions.aggregate(
                total_members=Count("member", distinct=True)
            )["total_members"]
            or 0
        )

        return success_response(
            "Data fetched",
            data,
            status_code=200,
            total_amount=total_amount,
            total_members=total_members,
            total_count=len(data),
        )