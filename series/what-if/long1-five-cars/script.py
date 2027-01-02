"""5 CARS vs THE SPEED BUMP THAT KEEPS GETTING BIGGER (16:9, about 6.5 min, Now It's You). One list: (id, who, text).
N = narrator, NAN 84, CHAD supercar then monster truck, TONY ice cream van, KEITH the number nine bus, DAVE shopping trolley.
The clue: the only rule is "get to the other side", and a little road round the bump (with an old man and his dog on it) is in the picture from round one."""
L = [
 # cold open
 ('o1','N',"In a few minutes, this bus will be in two pieces."), ('o2','N',"This man will be in space."),
 ('o3','N',"And it all starts with this. A ten centimetre speed bump."), ('o4','N',"Every round, it gets bigger. And bigger. And bigger."),
 ('o5','N',"Five drivers. One rule. Get to the other side."), ('o6','N',"Last one left wins the golden duck. But if nobody makes it, the bump wins."),
 # meet them
 ('m1','N',"Driver one is Nan. She's eighty four. She hasn't actually entered. She's just going to the shop for some milk."), ('n1','NAN',"Is there a queue, love?"),
 ('m2','N',"Driver two is Chad. His car cost three hundred thousand pounds."), ('c1','CHAD',"Three hundred and ten."),
 ('m3','N',"Driver three is Tony. His music doesn't turn off. We did ask."), ('t1','TONY',"It really doesn't."),
 ('m4','N',"Driver four is Keith, with the number nine bus. There are eight people on board. Nobody has told them."), ('k1','KEITH',"Hold tight, please."),
 ('m5','N',"And driver five is Dave. Dave has a shopping trolley, a fire extinguisher, and no brakes."), ('d1','DAVE',"Do I need brakes?"),
 ('m6','N',"The duck is the judge. The duck's decision is final."),
 # round 1: 10 cm
 ('a1','N',"Round one. Ten centimetres."), ('n2','NAN',"Ooh."), ('a2','N',"Nan's over."), ('a3','N',"Tony's over. The music skipped. It did not stop."),
 ('a4','N',"The bus is over. Somebody has pressed the stop button. Keith is not stopping."), ('a5','N',"Dave leaves the trolley. Dave comes back to the trolley. Dave's over."),
 ('a6','N',"And now, the favourite."), ('c2','CHAD',"Watch this."), ('a7','N',"Chad's car is four centimetres off the ground. The speed bump is ten."),
 ('a8','N',"Chad is out."), ('c3','CHAD',"It's a very good car!"), ('a9','N',"It just got beaten by something a dog can step over."),
 # round 2: 50 cm
 ('b1','N',"Round two. Fifty centimetres. That's up to your knee."), ('b2','N',"Now, buses don't jump."), ('b3','N',"They do now."),
 ('b4','N',"Tony goes over fast. His ice cream goes over slower."), ('b5','N',"Chad has sat down to watch. Chad has sprinkles."),
 ('b6','N',"Dave has found the button on the fire extinguisher."), ('b7','N',"It turns out, it only has one speed."),
 ('b8','N',"And Nan goes over at nine miles an hour."), ('n3','NAN',"They want to get this road fixed."), ('b9','N',"Everybody's through. The duck looks disappointed."),
 # round 3: 1.5 m
 ('e1','N',"Round three. One and a half metres. It's now taller than the duck."), ('e2','N',"Nan's in first gear. Nan is always in first gear."),
 ('e3','N',"Tony's through. He even served a customer."), ('e4','N',"And Dave is holding on to the ice cream van. That's not in the rules. But nothing's in the rules."),
 ('e5','N',"Then, the bus. It gets half way."), ('e6','N',"And it stays there."), ('k2','KEITH',"This bus is being held here, to even out the gaps in the service."),
 ('e7','N',"But the passengers have a plan. Everybody, move to the front."), ('e8','N',"It's working."), ('e9','N',"It's working a bit too much."),
 ('k3','KEITH',"All change, please."), ('e10','N',"The front half made it. The back half didn't. The duck says half a bus is not a bus."), ('e11','N',"Keith is out. Both of him."),
 # round 4: 4 m
 ('f1','N',"Round four. Four metres. That's nearly as tall as a double decker bus. We used to have one of those."), ('f2','N',"Hang on. Who's that?"),
 ('f3','N',"It's Chad. He's bought a monster truck."), ('c4','CHAD',"Four hundred and ten!"), ('f4','N',"That was his own car."),
 ('f5','N',"The duck checks the rules. There's still only one. Chad's back in."), ('f6','N',"And four metres is nothing, when your wheels are two metres tall."),
 ('f7','N',"Dave has brought more fire extinguishers."), ('f8','N',"Dave is through. Dave is also through a hedge."),
 ('f9','N',"Nan stops at the top."), ('n4','NAN',"Ooh, I can see the shop from here."),
 ('f10','N',"So, Tony needs a run up."), ('f11','N',"He's nearly there."), ('f12','N',"He's very nearly there."), ('f13','N',"The van stops. The music doesn't."), ('f14','N',"The music has stopped."), ('f15','N',"Tony's out. It's the best day of everyone's life."),
 # round 5: 12 m
 ('g1','N',"Round five. Twelve metres. That's a four storey building."), ('g2','N',"There are three left. A monster truck, a shopping trolley, and Nan."),
 ('g3','N',"Chad gets over, mostly by shouting."), ('g4','N',"Then, it's Dave. He's got twelve fire extinguishers now."), ('d2','DAVE',"I've done the maths."), ('g5','N',"He has not done the maths."),
 ('g6','N',"He went over it. That's the good news."), ('g7','N',"He hasn't come down. That's the other news."), ('g8','N',"The duck waits."), ('g9','N',"Dave's out. Well. Up. But out."),
 ('g10','N',"And then, Nan. It takes her six minutes. She stops for a sandwich."), ('g11','N',"On the way down, she hits thirty miles an hour. It's a personal best."),
 # final: 60 m
 ('h1','N',"The final. Sixty metres. That's a twenty storey building, made of rubber."), ('h2','N',"And there are two drivers left. Chad, in a four hundred thousand pound monster truck. And Nan, who would still like some milk."),
 ('c5','CHAD',"Out of the way, Nan!"), ('h3','N',"Chad goes flat out."), ('h4','N',"He's nearly there. Oh, he's so nearly there."), ('c6','CHAD',"Yes! Yes! Yes!"), ('h5','N',"One metre from the top."), ('c7','CHAD',"No."),
 ('h6','N',"And that's gravity."), ('h7','N',"Chad has now broken seven hundred thousand pounds of car in one afternoon. Chad is out. Again."),
 ('h8','N',"So, it's down to Nan. If she doesn't make it, the bump wins."), ('h9','N',"Nobody has ever driven over anything this big."), ('h10','N',"Nan is indicating."), ('h11','N',"Why is Nan indicating?"),
 ('i1','N',"There's a road."), ('i2','N',"There has been a road the whole time."), ('i3','N',"One rule. Get to the other side."), ('i4','N',"Nobody said you had to go over it."), ('i5','N',"Nan wins!"),
 # the shop
 ('j1','N',"And Nan finally got to the shop."), ('n5','NAN',"Oh. I need a trolley."), ('n6','NAN',"Ooh, lovely. Thank you, dear."), ('d3','DAVE',"No problem."),
 ('j2','N',"She uses the golden duck to hold the door open."), ('j3','N',"So, did Nan cheat? Tell the duck. And if you think you could do better, there's one on the channel where you drive."),
]
