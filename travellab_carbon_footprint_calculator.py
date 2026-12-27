"""Travel Carbon Footprint Calculator - CO2 by transport mode."""
# kg CO2 per passenger-km (illustrative averages)
FACTORS={"flight_short":0.255,"flight_long":0.195,"train":0.041,"bus":0.105,
         "car_petrol":0.192,"car_ev":0.053,"motorbike":0.103,"ferry":0.115}
OCCUPANCY={"car_petrol":1,"car_ev":1}  # per-vehicle factors divided by occupants below

def emissions(distance_km, mode, passengers=1, round_trip=False):
    dist=distance_km*2 if round_trip else distance_km
    per_pax=FACTORS[mode]*dist
    if mode in OCCUPANCY: per_pax/=max(1,passengers)
    return round(per_pax,1)

def compare(distance_km, passengers=2):
    rows=[(m,emissions(distance_km,m,passengers)) for m in FACTORS]
    return sorted(rows,key=lambda x:x[1])

def offset(kg_co2, price_per_tonne_inr=1500):
    return {"cost_inr":round(kg_co2/1000*price_per_tonne_inr,0),
            "trees_year":round(kg_co2/21,1)}  # one tree absorbs ~21 kg/year

def main():
    print("Travel Carbon Footprint Demo - 1150 km Delhi-Mumbai, per passenger")
    for mode,kg in compare(1150,passengers=2):
        bar="#"*int(kg/10)
        print(f"  {mode:<14} {kg:>7} kg CO2  {bar}")
    flight=emissions(1150,"flight_short")
    print(f"\nOffsetting one short flight ({flight} kg): {offset(flight)}")

if __name__=="__main__": main()
