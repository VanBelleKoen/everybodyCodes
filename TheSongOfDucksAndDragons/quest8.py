"""
The Song of Ducks and Dragons [2025]
Quest 8: String-Art
https://everybody.codes/event/2025/quests/8
"""
import math


def get_nail_position(nail, num_nails):
    """Get the (x, y) position of a nail on a unit circle."""
    angle = 2 * math.pi * (nail - 1) / num_nails
    return (math.cos(angle), math.sin(angle))


def segments_intersect(p1, p2, p3, p4):
    """
    Check if line segment p1-p2 intersects with line segment p3-p4.
    Uses the cross product method.
    """
    def ccw(A, B, C):
        return (C[1] - A[1]) * (B[0] - A[0]) > (B[1] - A[1]) * (C[0] - A[0])
    
    # Check if segments share an endpoint - if so, they don't "cross"
    eps = 1e-10
    if (abs(p1[0] - p3[0]) < eps and abs(p1[1] - p3[1]) < eps) or \
       (abs(p1[0] - p4[0]) < eps and abs(p1[1] - p4[1]) < eps) or \
       (abs(p2[0] - p3[0]) < eps and abs(p2[1] - p3[1]) < eps) or \
       (abs(p2[0] - p4[0]) < eps and abs(p2[1] - p4[1]) < eps):
        return False
    
    return ccw(p1, p3, p4) != ccw(p2, p3, p4) and ccw(p1, p2, p3) != ccw(p1, p2, p4)


def count_center_passes(sequence, num_nails):
    """
    Count how many times the thread passes through the center of the circle.
    
    A line between two nails passes through the center if and only if
    the nails are directly opposite each other (separated by num_nails/2).
    """
    count = 0
    for i in range(len(sequence) - 1):
        nail1 = sequence[i]
        nail2 = sequence[i + 1]
        distance = abs(nail1 - nail2)
        if distance == num_nails // 2:
            count += 1
    return count


def count_knots(sequence, num_nails):
    """
    Count the total number of knots needed (line intersections).
    Each time a new thread crosses an existing thread, we tie a knot.
    """
    # Get nail positions on the circle
    positions = {}
    for nail in set(sequence):
        positions[nail] = get_nail_position(nail, num_nails)
    
    # Build list of line segments
    segments = []
    for i in range(len(sequence) - 1):
        p1 = positions[sequence[i]]
        p2 = positions[sequence[i + 1]]
        segments.append((p1, p2))
    
    # Count intersections
    total_knots = 0
    for i in range(len(segments)):
        for j in range(i):
            if segments_intersect(segments[j][0], segments[j][1], 
                                segments[i][0], segments[i][1]):
                total_knots += 1
    
    return total_knots


def part1(filepath: str = "quest8.txt", num_nails: int = 32):
    """Count how many times the thread passes through the center."""
    with open(filepath, 'r') as f:
        sequence_str = f.read().strip()
    
    sequence = [int(x) for x in sequence_str.split(',')]
    result = count_center_passes(sequence, num_nails)
    
    print(f"Part 1: {result}")
    return result


def part2(filepath: str = "quest8.txt", num_nails: int = 256):
    """Count the total number of knots needed."""
    with open(filepath, 'r') as f:
        sequence_str = f.read().strip()
    
    sequence = [int(x) for x in sequence_str.split(',')]
    result = count_knots(sequence, num_nails)
    
    print(f"Part 2: {result}")
    return result


def count_threads_cut(cut_nail1, cut_nail2, sequence, num_nails, positions):
    """
    Count how many threads are cut by a strike between two nails.
    A thread is cut if it intersects with the cut line.
    """
    cut_p1 = positions[cut_nail1]
    cut_p2 = positions[cut_nail2]
    
    # Count how many thread segments intersect with the cut
    count = 0
    for i in range(len(sequence) - 1):
        n1, n2 = sequence[i], sequence[i + 1]
        
        # Skip threads that only touch at one nail (not cut, just touching)
        if (n1 == cut_nail1 or n1 == cut_nail2) and (n2 == cut_nail1 or n2 == cut_nail2):
            # Thread connects the two cut nails - this IS cut
            count += 1
        elif (n1 == cut_nail1 or n1 == cut_nail2 or n2 == cut_nail1 or n2 == cut_nail2):
            # Thread only touches one of the cut nails - NOT cut (just touching at endpoint)
            continue
        else:
            # Check intersection for threads that don't touch the cut nails
            thread_p1 = positions[n1]
            thread_p2 = positions[n2]
            if segments_intersect(cut_p1, cut_p2, thread_p1, thread_p2):
                count += 1
    
    return count


def find_best_cut(sequence, num_nails):
    """
    Find the cut between two nails that cuts the most threads.
    """
    # Pre-compute all nail positions
    positions = {}
    for nail in range(1, num_nails + 1):
        positions[nail] = get_nail_position(nail, num_nails)
    
    max_cuts = 0
    best_cut = None
    
    # Try all possible cuts between any two nails
    for nail1 in range(1, num_nails + 1):
        for nail2 in range(nail1 + 1, num_nails + 1):
            cuts = count_threads_cut(nail1, nail2, sequence, num_nails, positions)
            if cuts > max_cuts:
                max_cuts = cuts
                best_cut = (nail1, nail2)
    
    return max_cuts, best_cut


def part3(filepath: str = "quest8.txt", num_nails: int = 256):
    """Find the maximum number of threads that can be cut with a single strike."""
    with open(filepath, 'r') as f:
        sequence_str = f.read().strip()
    
    sequence = [int(x) for x in sequence_str.split(',')]
    result, best_cut = find_best_cut(sequence, num_nails)
    
    print(f"Part 3: {result}")
    return result


if __name__ == "__main__":
    part1()
    part2()
    part3()
