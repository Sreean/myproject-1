from django.shortcuts import render

# Create your views here.
def sum(request):
    return render(request,'calcutate.html')

def result(request):
    if request.method == 'POST':
        # Fetching elements from the form safely
        try:
            n1 = float(request.POST.get('num1', 0))
            n2 = float(request.POST.get('num2', 0))
            operation = request.POST.get('operation')
        except ValueError:
            return render(request, 'rslt.html', {'error': 'Invalid numbers provided.'})

        # Performing operations based on dropdown choice
        if operation == 'add':
            res = n1 + n2
            op_name = "Addition"
        elif operation == 'subtract':
            res = n1 - n2
            op_name = "Subtraction"
        elif operation == 'multiply':
            res = n1 * n2
            op_name = "Multiplication"
        elif operation == 'divide':
            if n2 == 0:
                return render(request, 'rslt.html', {'error': 'Cannot divide by zero!'})
            res = n1 / n2
            op_name = "Division"
        else:
            res = "Unknown Operation"
            op_name = "Error"

        # Pass the calculated values over to the new results page
        context = {
            'n1': n1,
            'n2': n2,
            'operation': op_name,
            'S': res
        }
        return render(request, 'rslt.html', context)
        
    return render(request, 'calculate.html')