import datetime

def parse_time(t_str):
    return datetime.datetime.strptime(t_str, "%Y-%m-%d %H:%M:%S")

def berkeley_algorithm(master, nodes):
    all_times = nodes.copy()
    all_times['master'] = master
    
    print(f"All clocks being checked: {all_times.keys()}")

    ts_map = {}
    for name, time_obj in all_times.items():
        ts_map[name] = time_obj.timestamp()

    print(f"Times converted to seconds (timestamps): {ts_map}")

    all_ts = ts_map.values()
    
    total = sum(all_ts)
    
    count = len(all_ts)

    try:
        avg_ts = total / count
    except ZeroDivisionError:
        print("Error: No clocks provided. Returning master time.")
        return master, {} 

    avg_time = datetime.datetime.fromtimestamp(avg_ts)
    
    print(f"Calculated average time: {avg_time}")

    offsets = {}
    for name, ts in ts_map.items():
        diff = avg_ts - ts
        offsets[name] = diff

    return avg_time, offsets

def main():
    master_time = parse_time("2025-11-10 16:00:10")
    time_a = parse_time("2025-11-10 16:00:05")
    time_b = parse_time("2025-11-10 16:00:18")

    slave_nodes = {
        'slave1': time_a,
        'slave2': time_b,
    }

    print("--- Initial State ---")
    print(f"Master: {master_time}")
    print(f"Slave1: {time_a}")
    print(f"Slave2: {time_b}")
    print("----------------------\n")

    new_time, adjustments = berkeley_algorithm(master_time, slave_nodes)

    print("\n--- Synchronization Results ---")
    print(f"New Synchronized Time (Average): {new_time}\n")
    print("Clock Adjustments (in seconds):")
    for name, diff in adjustments.items():
        print(f"  {name} needs to adjust by: {diff:+.2f} seconds")

if __name__ == '__main__':
    main()