def create(data):
 if not isinstance(data.get('quantity'), int) or data['quantity'] <= 0:0:
 return 422, {'error': 'Quantity must be positive'} 
return 201, {'id': 'R-001', **data}
for sample in [{'quantity': 3}, {'quantity': 0}]:
 print(create(sample))