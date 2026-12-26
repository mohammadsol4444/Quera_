def fruits(fruit_list):
    f_name = [fruit['name'] for fruit in fruit_list if 
            fruit['shape'] == 'sphere' and
            300<=fruit['mass'] <= 600 and
            100<=fruit['volume'] <=500]
    
    return {name:f_name.count(name) for name in set(f_name)}
