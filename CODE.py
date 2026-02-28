for i in range(1, ITERATIONS + 1):
    print(f"--- Iteration {i}/{ITERATIONS} ---")
    
    for mh in MANHOLES:
        # Generate Mock Data
        water_level = random.uniform(0, 100)
        flow_rate = random.uniform(0, 100)
        ph_value = random.uniform(5, 9)

        print(f"[{mh}] Level: {water_level:.1f}% | Flow: {flow_rate:.1f}% | pH: {ph_value:.2f}")

        # Alert Logic
        alerts = []
        
        # 1. Overflow Alert
        if water_level > 80:
            alerts.append("OVERFLOW DETECTED")
        
        # 2. Blockage Alert (Logic: High level but low flow)
        if water_level > 80 and flow_rate < 20:
            alerts.append("BLOCKAGE DETECTED")
        
        # 3. Pollution Alert
        if ph_value < 6 or ph_value > 8:
            alerts.append("POLLUTION DETECTED")

        # Print Alerts
        for alert in alerts:
            print(f"  !! ALERT: {mh} – {alert} !!")

    print("-" * 40)
    time.sleep(INTERVAL)

print("Simulation Complete.")