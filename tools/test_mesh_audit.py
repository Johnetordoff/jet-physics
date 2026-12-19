import unittest
from mesh_audit import mesh
# Unit tetrahedron: positive oriented volume 1/6.
a,b,c,d=(0.,0.,0.),(1.,0.,0.),(0.,1.,0.),(0.,0.,1.)
tet=[(a,c,b),(a,b,d),(a,d,c),(b,c,d)]
class TestTopology(unittest.TestCase):
    def test_closed_tetra(self):
        r=mesh(tet,'millimeter')
        self.assertTrue(r['topology_pass']);self.assertEqual(r['components'],1)
        self.assertAlmostEqual(r['signed_volume'],1/6,places=4)
    def test_open_face(self):
        r=mesh(tet[:-1],'millimeter')
        self.assertFalse(r['topology_pass']);self.assertEqual(r['boundary_edges'],3)
    def test_reverse_face(self):
        r=mesh(tet[:-1]+[tet[-1][::-1]],'millimeter')
        self.assertFalse(r['topology_pass']);self.assertEqual(r['winding_conflicts'],3)
    def test_inverted_shell(self):
        r=mesh([f[::-1] for f in tet],'millimeter')
        self.assertFalse(r['topology_pass']);self.assertEqual(r['nonpositive_volume_components'],1)
    def test_degenerate(self):
        r=mesh(tet+[(a,a,b)],'millimeter')
        self.assertFalse(r['topology_pass']);self.assertEqual(r['degenerate_triangles'],1)
    def test_duplicate(self):
        r=mesh(tet+[tet[0]],'millimeter')
        self.assertFalse(r['topology_pass']);self.assertEqual(r['duplicate_triangles'],1)
    def test_vertex_contact(self):
        other=[tuple(tuple(-x for x in p) for p in f[::-1]) for f in tet]
        r=mesh(tet+other,'millimeter')
        self.assertFalse(r['topology_pass']);self.assertEqual(r['nonmanifold_vertex_links'],1)
    def test_fit_separate_from_topology(self):
        big=[tuple(tuple(x*200 for x in p) for p in f) for f in tet]
        r=mesh(big,'millimeter')
        self.assertTrue(r['topology_pass']);self.assertFalse(r['bed_180mm_axis_aligned_fit'])
if __name__=='__main__':unittest.main()
