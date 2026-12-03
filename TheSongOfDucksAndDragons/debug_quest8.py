import math

def get_nail_position(nail, num_nails):
    angle = 2 * math.pi * (nail - 1) / num_nails
    return (math.cos(angle), math.sin(angle))

def segments_intersect(p1, p2, p3, p4):
    def ccw(A, B, C):
        return (C[1] - A[1]) * (B[0] - A[0]) > (B[1] - A[1]) * (C[0] - A[0])
    
    eps = 1e-9
    if (abs(p1[0] - p3[0]) < eps and abs(p1[1] - p3[1]) < eps) or \
       (abs(p1[0] - p4[0]) < eps and abs(p1[1] - p4[1]) < eps) or \
       (abs(p2[0] - p3[0]) < eps and abs(p2[1] - p3[1]) < eps) or \
       (abs(p2[0] - p4[0]) < eps and abs(p2[1] - p4[1]) < eps):
        return False
    
    return ccw(p1, p3, p4) != ccw(p2, p3, p4) and ccw(p1, p2, p3) != ccw(p1, p2, p4)

def count_threads_cut(cut_nail1, cut_nail2, sequence, num_nails, positions):
    cut_p1 = positions[cut_nail1]
    cut_p2 = positions[cut_nail2]
    
    count = 0
    for i in range(len(sequence) - 1):
        n1, n2 = sequence[i], sequence[i + 1]
        
        if (n1 == cut_nail1 and n2 == cut_nail2) or \
           (n1 == cut_nail2 and n2 == cut_nail1):
            count += 1
        else:
            thread_p1 = positions[n1]
            thread_p2 = positions[n2]
            if segments_intersect(cut_p1, cut_p2, thread_p1, thread_p2):
                count += 1
    
    return count

with open('quest8.txt', 'r') as f:
    sequence = [int(x) for x in f.read().strip().split(',')]

num_nails = 256
positions = {}
for nail in range(1, num_nails + 1):
    positions[nail] = get_nail_position(nail, num_nails)

# Find top 10 cuts
results = []
for nail1 in range(1, num_nails + 1):
    if nail1 % 50 == 0:
        print(f"Processing nail {nail1}/256...")
    for nail2 in range(nail1 + 1, num_nails + 1):
        cuts = count_threads_cut(nail1, nail2, sequence, num_nails, positions)
        results.append((cuts, nail1, nail2))

results.sort(reverse=True)
print("\nTop 10 cuts:")
for i, (cuts, n1, n2) in enumerate(results[:10], 1):
    print(f"{i}. Nails {n1}-{n2}: {cuts} threads")
