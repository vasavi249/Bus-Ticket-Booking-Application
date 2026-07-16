import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Passenger, Bus, Route, Booking, Payment

def parse_body(request):
    try:
        return json.loads(request.body)
    except json.JSONDecodeError:
        return {}

# --- PASSENGER APIs ---
@csrf_exempt
def add_passenger(request):
    if request.method == 'POST':
        data = parse_body(request)
        passenger = Passenger.objects.create(
            full_name=data.get('full_name'),
            email=data.get('email'),
            phone=data.get('phone'),
            gender=data.get('gender'),
            address=data.get('address'),
            password=data.get('password')
        )
        return JsonResponse({'message': 'Passenger added successfully', 'id': passenger.passenger_id})
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def get_passengers(request):
    if request.method == 'GET':
        passengers = list(Passenger.objects.values())
        return JsonResponse(passengers, safe=False)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def update_passenger(request, id):
    if request.method == 'PUT':
        data = parse_body(request)
        try:
            passenger = Passenger.objects.get(passenger_id=id)
            for key, value in data.items():
                setattr(passenger, key, value)
            passenger.save()
            return JsonResponse({'message': 'Passenger updated successfully'})
        except Passenger.DoesNotExist:
            return JsonResponse({'error': 'Passenger not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def delete_passenger(request, id):
    if request.method == 'DELETE':
        try:
            passenger = Passenger.objects.get(passenger_id=id)
            passenger.delete()
            return JsonResponse({'message': 'Passenger deleted successfully'})
        except Passenger.DoesNotExist:
            return JsonResponse({'error': 'Passenger not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def login_passenger(request):
    if request.method == 'POST':
        data = parse_body(request)
        try:
            passenger = Passenger.objects.get(email=data.get('email'), password=data.get('password'))
            return JsonResponse({'message': 'Login successful', 'id': passenger.passenger_id, 'name': passenger.full_name})
        except Passenger.DoesNotExist:
            return JsonResponse({'error': 'Invalid credentials'}, status=401)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

# --- BUS APIs ---
@csrf_exempt
def add_bus(request):
    if request.method == 'POST':
        data = parse_body(request)
        bus = Bus.objects.create(
            bus_name=data.get('bus_name'),
            bus_number=data.get('bus_number'),
            bus_type=data.get('bus_type'),
            total_seats=data.get('total_seats'),
            operator_name=data.get('operator_name')
        )
        return JsonResponse({'message': 'Bus added successfully', 'id': bus.bus_id})
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def get_buses(request):
    if request.method == 'GET':
        buses = list(Bus.objects.values())
        return JsonResponse(buses, safe=False)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def update_bus(request, id):
    if request.method == 'PUT':
        data = parse_body(request)
        try:
            bus = Bus.objects.get(bus_id=id)
            for key, value in data.items():
                setattr(bus, key, value)
            bus.save()
            return JsonResponse({'message': 'Bus updated successfully'})
        except Bus.DoesNotExist:
            return JsonResponse({'error': 'Bus not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def delete_bus(request, id):
    if request.method == 'DELETE':
        try:
            bus = Bus.objects.get(bus_id=id)
            bus.delete()
            return JsonResponse({'message': 'Bus deleted successfully'})
        except Bus.DoesNotExist:
            return JsonResponse({'error': 'Bus not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

# --- ROUTE APIs ---
@csrf_exempt
def add_route(request):
    if request.method == 'POST':
        data = parse_body(request)
        route = Route.objects.create(
            bus_name=data.get('bus_name'),
            source=data.get('source'),
            destination=data.get('destination'),
            departure_time=data.get('departure_time'),
            arrival_time=data.get('arrival_time'),
            fare=data.get('fare')
        )
        return JsonResponse({'message': 'Route added successfully', 'id': route.route_id})
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def get_routes(request):
    if request.method == 'GET':
        routes = list(Route.objects.values())
        return JsonResponse(routes, safe=False)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def update_route(request, id):
    if request.method == 'PUT':
        data = parse_body(request)
        try:
            route = Route.objects.get(route_id=id)
            for key, value in data.items():
                setattr(route, key, value)
            route.save()
            return JsonResponse({'message': 'Route updated successfully'})
        except Route.DoesNotExist:
            return JsonResponse({'error': 'Route not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def delete_route(request, id):
    if request.method == 'DELETE':
        try:
            route = Route.objects.get(route_id=id)
            route.delete()
            return JsonResponse({'message': 'Route deleted successfully'})
        except Route.DoesNotExist:
            return JsonResponse({'error': 'Route not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

# --- BOOKING APIs ---
@csrf_exempt
def add_booking(request):
    if request.method == 'POST':
        data = parse_body(request)
        booking = Booking.objects.create(
            passenger_name=data.get('passenger_name'),
            bus_name=data.get('bus_name'),
            source=data.get('source'),
            destination=data.get('destination'),
            journey_date=data.get('journey_date'),
            seat_number=data.get('seat_number'),
            ticket_price=data.get('ticket_price'),
            booking_status=data.get('booking_status', 'Confirmed')
        )
        return JsonResponse({'message': 'Booking added successfully', 'id': booking.booking_id})
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def get_bookings(request):
    if request.method == 'GET':
        bookings = list(Booking.objects.values())
        return JsonResponse(bookings, safe=False)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def update_booking(request, id):
    if request.method == 'PUT':
        data = parse_body(request)
        try:
            booking = Booking.objects.get(booking_id=id)
            for key, value in data.items():
                setattr(booking, key, value)
            booking.save()
            return JsonResponse({'message': 'Booking updated successfully'})
        except Booking.DoesNotExist:
            return JsonResponse({'error': 'Booking not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def delete_booking(request, id):
    if request.method == 'DELETE':
        try:
            booking = Booking.objects.get(booking_id=id)
            booking.delete()
            return JsonResponse({'message': 'Booking deleted successfully'})
        except Booking.DoesNotExist:
            return JsonResponse({'error': 'Booking not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

# --- PAYMENT APIs ---
@csrf_exempt
def add_payment(request):
    if request.method == 'POST':
        data = parse_body(request)
        payment = Payment.objects.create(
            booking_id=data.get('booking_id'),
            passenger_name=data.get('passenger_name'),
            amount=data.get('amount'),
            payment_method=data.get('payment_method'),
            payment_status=data.get('payment_status', 'Success'),
            transaction_id=data.get('transaction_id')
        )
        return JsonResponse({'message': 'Payment added successfully', 'id': payment.payment_id})
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def get_payments(request):
    if request.method == 'GET':
        payments = list(Payment.objects.values())
        return JsonResponse(payments, safe=False)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def update_payment(request, id):
    if request.method == 'PUT':
        data = parse_body(request)
        try:
            payment = Payment.objects.get(payment_id=id)
            for key, value in data.items():
                setattr(payment, key, value)
            payment.save()
            return JsonResponse({'message': 'Payment updated successfully'})
        except Payment.DoesNotExist:
            return JsonResponse({'error': 'Payment not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@csrf_exempt
def delete_payment(request, id):
    if request.method == 'DELETE':
        try:
            payment = Payment.objects.get(payment_id=id)
            payment.delete()
            return JsonResponse({'message': 'Payment deleted successfully'})
        except Payment.DoesNotExist:
            return JsonResponse({'error': 'Payment not found'}, status=404)
    return JsonResponse({'error': 'Invalid request method'}, status=400)
