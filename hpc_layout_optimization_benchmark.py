
import time, numpy as np
DT = 0.1; DAMP = 0.999
def make_data_aos(n):
    dt = np.dtype([('x','f8'),('y','f8'),('z','f8'),('vx','f8'),('vy','f8'),('vz','f8')])
    arr = np.zeros(n, dtype=dt)
    rng = np.random.default_rng(0)
    arr['x'] = rng.random(n); arr['y'] = rng.random(n); arr['z'] = rng.random(n)
    arr['vx'] = rng.normal(0,0.01,n); arr['vy'] = rng.normal(0,0.01,n); arr['vz'] = rng.normal(0,0.01,n)
    return arr
def make_data_soa(n):
    rng = np.random.default_rng(0)
    x = rng.random(n); y = rng.random(n); z = rng.random(n)
    vx = rng.normal(0,0.01,n); vy = rng.normal(0,0.01,n); vz = rng.normal(0,0.01,n)
    return x,y,z,vx,vy,vz
def update_aos_numpy(particles):
    particles['x'] += particles['vx'] * DT
    particles['y'] += particles['vy'] * DT
    particles['z'] += particles['vz'] * DT
    particles['vx'] *= 0.999; particles['vy'] *= 0.999; particles['vz'] *= 0.999
def update_soa_numpy(x,y,z,vx,vy,vz):
    x += vx * DT; y += vy * DT; z += vz * DT
    vx *= 0.999; vy *= 0.999; vz *= 0.999
    return x,y,z,vx,vy,vz
def bench_once(n, steps=60):
    A = make_data_aos(n); B = make_data_soa(n)
    t0=time.perf_counter()
    for _ in range(steps): update_aos_numpy(A)
    aos_t=time.perf_counter()-t0
    x,y,z,vx,vy,vz = B
    t0=time.perf_counter()
    for _ in range(steps): x,y,z,vx,vy,vz = update_soa_numpy(x,y,z,vx,vy,vz)
    soa_t=time.perf_counter()-t0
    return aos_t, soa_t
if __name__ == "__main__":
    for n in [10_000,50_000,100_000,200_000,400_000]:
        aos, soa = bench_once(n)
        print(f"n={n:7d}  AoS={aos:.4f}s  SoA={soa:.4f}s  speedup={aos/soa:.2f}x")
