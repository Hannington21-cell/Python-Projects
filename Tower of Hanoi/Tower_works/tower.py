def hanoi_solver(n):
    # Create the three rods
    source = list(range(n, 0, -1))
    auxiliary = []
    target = []

    # Store all states as strings
    moves = []

    # Save the initial state
    moves.append(f"{source} {auxiliary} {target}")

    # Recursive function to solve Tower of Hanoi
    def solve(num_disks, from_rod, aux_rod, to_rod):
        if num_disks == 1:
            # Move one disk
            disk = from_rod.pop()
            to_rod.append(disk)

            # Record the move
            moves.append(f"{source} {auxiliary} {target}")
            return

        # Move n-1 disks to auxiliary rod
        solve(num_disks - 1, from_rod, to_rod, aux_rod)

        # Move largest disk to target rod
        disk = from_rod.pop()
        to_rod.append(disk)

        # Record the move
        moves.append(f"{source} {auxiliary} {target}")

        # Move n-1 disks from auxiliary to target
        solve(num_disks - 1, aux_rod, from_rod, to_rod)

    # Start solving
    solve(n, source, auxiliary, target)

    # Return all moves as one string
    return "\n".join(moves)