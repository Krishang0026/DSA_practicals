EPS = 1e-6


def is_equal(x, y):
    """Return True when x and y should be treated as equal."""
    return abs(x - y) <= EPS


def is_less(x, y):
    """Return True when x is definitely smaller than y."""
    return x < y - EPS


def is_greater(x, y):
    """Return True when x is definitely greater than y."""
    return x > y + EPS


def is_less_equal(x, y):
    """Return True when x should be treated as less than or equal to y."""
    return not is_greater(x, y)


def is_greater_equal(x, y):
    """Return True when x should be treated as greater than or equal to y."""
    return not is_less(x, y)


def magnitude(x):
    m = 0
    for i in range(len(x)):
        m += x[i] ** 2
    m = m ** 0.5
    return m


def updaty(t, t0, r, v, a):
    delta = t - t0
    p = []
    u = []

    for i in range(3):
        p.append(r[i] + v[i] * delta + 0.5 * a[i] * delta ** 2)
        u.append(v[i] + a[i] * delta)
    return p, u


def solve(A1, A2, B1, B2, C1, C2):
    C = A1 - A2
    B = B1 - B2
    A = 0.5 * (C1 - C2)
    if A == 0:
        if B != 0 and C / B < 0:
            return (-1 * C / B,)
        elif C == 0:
            return 'YES'
        else:
            return None
    D = B ** 2 - 4 * A * C
    if D < 0:
        return None
    if D == 0:
        a = (-1 * B) / (2 * A)
        if a >= 0:
            return (a,)
    else:
        a = (-1 * B - D ** 0.5) / (2 * A)

        b = a + 2 * ((D ** 0.5) / (2 * A))
        if a >= 0 and b >= 0:
            return (a, b)
        elif b >= 0:
            return (b,)
        elif a >= 0:
            return (a,)
        return None


def polysolve911(a, b):
    """
    a and b are lists of tuples containing pos,vel,acc
    """
    x1, x2 = a[0][0], b[0][0]
    y1, y2 = a[0][1], b[0][1]
    z1, z2 = a[0][2], b[0][2]

    u1, u2 = a[1][0], b[1][0]
    v1, v2 = a[1][1], b[1][1]
    w1, w2 = a[1][2], b[1][2]

    a1, a2 = a[2][0], b[2][0]
    b1, b2 = a[2][1], b[2][1]
    c1, c2 = a[2][2], b[2][2]

    t1 = solve(x1, x2, u1, u2, a1, a2)
    t2 = solve(y1, y2, v1, v2, b1, b2)
    t3 = solve(z1, z2, w1, w2, c1, c2)
    if t1 == None or t2 == None or t3 == None:
        return None
    if t1 == 'YES':
        if t2 == 'YES':
            if t3 == 'YES':
                return 0
            else:
                return t3[0]
        elif t3 == 'YES':
            return t2[0]
        else:
            for i in t2:
                for j in t3:
                    if abs(i - j) < 1e-4:
                        return i
    if t2 == 'YES':
        if t3 == 'YES':
            if t1 == 'YES':
                return 0
            else:
                return t1[0]
        elif t1 == 'YES':
            return t3[0]
        else:
            for i in t3:
                for j in t1:
                    if abs(i - j) < 1e-4:
                        return i

    if t3 == 'YES':
        if t1 == 'YES':
            if t2 == 'YES':
                return 0
            else:
                return t2[0]
        elif t2 == 'YES':
            return t1[0]
        else:
            for i in t1:
                for j in t2:
                    if abs(i - j) < 1e-4:
                        return i

    for i in t1:
        for j in t2:
            for k in t3:
                if abs(i - j) < 1e-4 and abs(j - k) < 1e-4:
                    return i
    return None


def check_all(a):
    flag = []
    for i in a:
        if a[i].state != "flying":
            continue
        for j in a:
            if a[j].state != "flying":
                continue
            if i != j:
                k = polysolve911((a[i].position, a[i].velocity, a[i].acceleration),
                                 (a[j].position, a[j].velocity, a[j].acceleration))
                if k != None:
                    flag.append((k, (i, j)))
    flag.sort()
    out = {}
    for i in flag:
        t = i[0]
        b = i[1][0]
        c = i[1][1]
        if b not in out:
            out[b] = t
        if c not in out:
            out[c] = t
    return out


class Flight:
    """A single aircraft."""

    def __init__(self, max_speed, position, velocity, time=0):
        """
        max_speed : int, the highest speed this flight may hold
        position : a tuple (x, y, z) of integers, where it starts
        velocity : a tuple (vx, vy, vz) of integers, its initial velocity

        A newly created flight has the given initial velocity and acceleration
        (0, 0, 0). Its status must already be correct at the moment it is
        created.
        """
        self.max_speed = max_speed
        self.position = position
        self.velocity = velocity
        self.acceleration = (0, 0, 0)
        self.time = time
        if is_greater(magnitude(self.velocity), self.max_speed):
            self.state = "accident"
        elif is_equal(self.position[2], 0) and is_equal(magnitude(self.velocity), 0) and is_equal(
                magnitude(self.acceleration), 0):
            self.state = "landed safely"
        elif is_less_equal(self.position[2], 0):
            self.state = "accident"
        else:
            self.state = "flying"

    def set_acceleration(self, time, acceleration):
        """
        time : the instant from which the new acceleration applies
        acceleration : a tuple (ax, ay, az) of integers

        A flight that has already finished ignores this instruction.
        """
        if self.status(time) != "flying":
            self.acceleration = None
        # self.position, self.velocity = list(
        #     map(tuple, updaty(time, self.time, self.position, self.velocity, self.acceleration)))
        # self.time = time

        self.acceleration = acceleration

    def status(self, time):
        """
        Return this flight’s status at the given instant: "flying",
        "accident" or "landed safely".
        """
        if self.state != "flying":
            return self.state
        self.position, self.velocity = list(
            map(tuple, updaty(time, self.time, self.position, self.velocity, self.acceleration)))
        self.time = time
        if is_greater(magnitude(self.velocity), self.max_speed):
            self.state = "accident"
        elif is_equal(self.position[2], 0) and is_equal(magnitude(self.velocity), 0) and is_equal(
                magnitude(self.acceleration), 0):
            self.state = "landed safely"
        elif is_less_equal(self.position[2], 0):
            self.state = "accident"
        return self.state


class AirTrafficControl:
    """The controller, which owns every flight."""

    def __init__(self):
        """Start a new session, with no flights, at time 0."""
        self.database = dict()

    def create(self, time, flight_id, max_speed, position, velocity):
        """Create a flight with the given position and initial velocity."""
        self.database[flight_id] = Flight(max_speed, position, velocity, time)

    def update(self, time, flight_id, acceleration):
        """Send an acceleration instruction to a flight at the given instant."""
        self.database[flight_id].set_acceleration(time, acceleration)

    def status(self, time, flight_id):
        """
        Return the status of the given flight at the given instant: "flying",
        "accident", "landed safely", or "does not exist" if no flight with
        that identifier has ever been created.
        """
        t = self.database[flight_id].time
        e = self.database[flight_id].status(time)
        if e != "flying":
            return e
        a = self.database[flight_id].position

        for i in self.database:
            s = self.database[i].status(time)
            if i == flight_id:
                continue
            elif s != "flying":
                continue
            elif a == self.database[i].position:
                self.database[flight_id].state = "accident"
                self.database[i].state = "accident"
                return "accident"
        # final = check_all(self.database)
        # delta = time - t
        # for i in final:
        #     if final[i] <= delta:
        #         self.database[i].state = "accident"
        return self.database[flight_id].state