#!/usr/bin/env python3
"""Scene graph — hierarchical transforms for 2D/3D scenes."""
import math, sys

class Transform:
    def __init__(self, x=0, y=0, rotation=0, sx=1, sy=1):
        self.x = x; self.y = y; self.rotation = rotation; self.sx = sx; self.sy = sy
    def matrix(self):
        c, s = math.cos(self.rotation), math.sin(self.rotation)
        return [[self.sx*c, -self.sy*s, self.x], [self.sx*s, self.sy*c, self.y], [0, 0, 1]]
    def apply(self, px, py):
        m = self.matrix()
        return m[0][0]*px + m[0][1]*py + m[0][2], m[1][0]*px + m[1][1]*py + m[1][2]

class SceneNode:
    def __init__(self, name, transform=None):
        self.name = name; self.transform = transform or Transform()
        self.children = []; self.parent = None; self.visible = True
    def add_child(self, child):
        child.parent = self; self.children.append(child); return child
    def world_position(self):
        x, y = self.transform.x, self.transform.y
        node = self.parent
        while node:
            x, y = node.transform.apply(x, y)
            node = node.parent
        return x, y
    def traverse(self, depth=0):
        wx, wy = self.world_position()
        vis = "✓" if self.visible else "✗"
        print(f"{'  '*depth}{vis} {self.name} local=({self.transform.x:.1f},{self.transform.y:.1f}) world=({wx:.1f},{wy:.1f})")
        for child in self.children: child.traverse(depth + 1)

if __name__ == "__main__":
    root = SceneNode("root", Transform(100, 100))
    car = root.add_child(SceneNode("car", Transform(50, 0)))
    wheel_l = car.add_child(SceneNode("wheel_L", Transform(-10, -5)))
    wheel_r = car.add_child(SceneNode("wheel_R", Transform(10, -5)))
    driver = car.add_child(SceneNode("driver", Transform(0, 5)))
    tree = root.add_child(SceneNode("tree", Transform(-30, 20)))
    tree.add_child(SceneNode("leaves", Transform(0, 15)))
    print("Scene Graph:"); root.traverse()
