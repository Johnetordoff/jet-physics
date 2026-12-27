from io import BytesIO
import unittest, zipfile
from mesh_audit import mesh, model, records
# Unit tetrahedron: positive oriented volume 1/6.
a,b,c,d=(0.,0.,0.),(1.,0.,0.),(0.,1.,0.),(0.,0.,1.)
tet=[(a,c,b),(a,b,d),(a,d,c),(b,c,d)]
class TestTopology(unittest.TestCase):
    def test_closed_tetra(self):
        r=mesh(tet,'millimeter')
        self.assertTrue(r['topology_pass']);self.assertEqual(r['components'],1)
        self.assertAlmostEqual(r['signed_volume'],1/6,places=4)
    def test_component_volume_is_translation_invariant(self):
        far=[tuple(tuple(20600+x/10 for x in p) for p in f) for f in tet]
        r=mesh(tet+far,'millimeter')
        self.assertTrue(r['topology_pass'])
        self.assertEqual(r['signed_volume'],round((1+0.1**3)/6,4))
    def test_offset_asymmetric_tetrahedron(self):
        points = [(-10.5, 20., 1.5), (-8.5, 20., 1.5),
                  (-10.5, 23., 1.5), (-10.5, 20., 5.5)]
        faces = [tuple(points[i] for i in face) for face in
                 [(0,2,1), (0,1,3), (0,3,2), (1,2,3)]]
        result = mesh(faces, 'millimeter')
        self.assertTrue(result['topology_pass'])
        self.assertEqual(result['signed_volume'], 4.0)

    def test_missing_coordinate_is_a_model_error(self):
        data=BytesIO()
        with zipfile.ZipFile(data,'w') as archive:
            archive.writestr('3D/a.model','<model><object><mesh><vertices><vertex x="0" y="0"/></vertices></mesh></object></model>')
        model(data.getvalue(),'missing-z.3mf')
        result=records.pop()
        self.assertFalse(result['topology_pass'])
        self.assertIn('z',result['error'])
    def assertRejected(self,faces,reason,count=1):
        r=mesh(faces,'millimeter')
        self.assertFalse(r['topology_pass'])
        self.assertEqual(r[reason],count)
    def test_open_face(self):
        self.assertRejected(tet[:-1],'boundary_edges',3)
    def test_reverse_face(self):
        self.assertRejected(tet[:-1]+[tet[-1][::-1]],'winding_conflicts',3)
    def test_inverted_shell(self):
        self.assertRejected([f[::-1] for f in tet],'nonpositive_volume_components')
    def test_degenerate(self):
        self.assertRejected(tet+[(a,a,b)],'degenerate_triangles')
    def test_duplicate(self):
        self.assertRejected(tet+[tet[0]],'duplicate_triangles')
    def test_vertex_contact(self):
        other=[tuple(tuple(-x for x in p) for p in f[::-1]) for f in tet]
        self.assertRejected(tet+other,'nonmanifold_vertex_links')
    def test_fit_separate_from_topology(self):
        big=[tuple(tuple(x*200 for x in p) for p in f) for f in tet]
        r=mesh(big,'millimeter')
        self.assertTrue(r['topology_pass']);self.assertFalse(r['bed_180mm_axis_aligned_fit'])
if __name__=='__main__':unittest.main()
