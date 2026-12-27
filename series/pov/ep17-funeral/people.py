S = lambda **k: [('expression/units/caucasian/' + a.replace('_', '-'), v) for a, v in k.items()]
TWIN = dict(sex='male', age='young', race='caucasian', hair='short02', haircol='#4a3020', eye='blue', shoes='shoes04')
PEOPLE = {
    'twin': dict(TWIN, clothes='male_casualsuit05'),
    'you': dict(TWIN, clothes='male_elegantsuit01', dark='#1a1a20'),
    'mum': dict(sex='female', age='old', race='caucasian', clothes='female_elegantsuit01', dark='#17161c', hair='long01', haircol='#a39c94', eye='bluegreen', shoes='shoes03'),
    'wife': dict(sex='female', age='young', race='caucasian', clothes='female_elegantsuit01', dark='#17161c', hair='long01', haircol='#5a2f1c', eye='green', shoes='shoes03', seed=3),
    'kid': dict(sex='female', age='child', race='caucasian', clothes='female_elegantsuit01', dark='#201c26', hair='braid01', haircol='#9a6a3a', eye='blue', shoes='shoes03', skin='YF'),
}
