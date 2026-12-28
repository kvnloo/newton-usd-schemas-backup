# SPDX-FileCopyrightText: Copyright (c) 2025 The Newton Developers
# SPDX-License-Identifier: Apache-2.0

import math
import unittest

from pxr import Gf, Plug, Sdf, Usd, UsdGeom, UsdPhysics, UsdShade

from newton_usd_schemas import CurvesDeformableMaterialAPI, Tokens, VbdCurvesMaterialAPI

USD_HAS_LIMITS = Usd.GetVersion() >= (0, 25, 11)


class TestNewtonCurvesDeformableMaterialAPI(unittest.TestCase):
    def setUp(self):
        self.stage: Usd.Stage = Usd.Stage.CreateInMemory()
        self.material = UsdShade.Material.Define(self.stage, "/CableMaterial").GetPrim()

    def test_api_registered(self):
        plug_type = Plug.Registry().FindTypeByName("NewtonCurvesDeformableMaterialAPI")
        self.assertEqual(plug_type.typeName, "NewtonCurvesDeformableMaterialAPI")
        schema_type = Usd.SchemaRegistry().GetSchemaTypeName("NewtonCurvesDeformableMaterialAPI")
        self.assertEqual(schema_type, Tokens.NewtonCurvesDeformableMaterialAPI)

    def test_api_application(self):
        self.assertFalse(self.material.HasAPI(Tokens.NewtonCurvesDeformableMaterialAPI))
        material = CurvesDeformableMaterialAPI.Apply(self.material)
        self.assertTrue(material)
        self.assertTrue(self.material.HasAPI(UsdPhysics.MaterialAPI))
        self.assertTrue(self.material.HasAPI(Tokens.NewtonCurvesDeformableMaterialAPI))

        for attr in (
            material.GetCurvesStretchDampingAttr(),
            material.GetCurvesShearDampingAttr(),
            material.GetCurvesBendDampingAttr(),
            material.GetCurvesTwistDampingAttr(),
        ):
            self.assertTrue(attr, attr.GetName())

    def test_api_limitations(self):
        prim = UsdGeom.Xform.Define(self.stage, "/NotMaterial").GetPrim()
        self.assertFalse(CurvesDeformableMaterialAPI.CanApply(prim))
        self.assertTrue(CurvesDeformableMaterialAPI.CanApply(self.material))

    def test_curves_stretch_damping(self):
        self.assertFalse(CurvesDeformableMaterialAPI(self.material).GetCurvesStretchDampingAttr())

        attr = CurvesDeformableMaterialAPI.Apply(self.material).GetCurvesStretchDampingAttr()
        self.assertTrue(attr)
        self.assertFalse(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), -math.inf)

        success = attr.Set(0.01)
        self.assertTrue(success)
        self.assertTrue(attr.HasAuthoredValue())
        self.assertAlmostEqual(attr.Get(), 0.01)

        if USD_HAS_LIMITS:
            hard = attr.GetHardLimits()
            self.assertTrue(hard.IsValid())
            self.assertAlmostEqual(hard.GetMinimum(), 0.0)
            self.assertIsNone(hard.GetMaximum())

    def test_curves_shear_damping(self):
        self.assertFalse(CurvesDeformableMaterialAPI(self.material).GetCurvesShearDampingAttr())

        attr = CurvesDeformableMaterialAPI.Apply(self.material).GetCurvesShearDampingAttr()
        self.assertTrue(attr)
        self.assertFalse(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), -math.inf)

        success = attr.Set(0.02)
        self.assertTrue(success)
        self.assertTrue(attr.HasAuthoredValue())
        self.assertAlmostEqual(attr.Get(), 0.02)

        if USD_HAS_LIMITS:
            hard = attr.GetHardLimits()
            self.assertTrue(hard.IsValid())
            self.assertAlmostEqual(hard.GetMinimum(), 0.0)
            self.assertIsNone(hard.GetMaximum())

    def test_curves_bend_damping(self):
        self.assertFalse(CurvesDeformableMaterialAPI(self.material).GetCurvesBendDampingAttr())

        attr = CurvesDeformableMaterialAPI.Apply(self.material).GetCurvesBendDampingAttr()
        self.assertTrue(attr)
        self.assertFalse(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), -math.inf)

        success = attr.Set(0.03)
        self.assertTrue(success)
        self.assertTrue(attr.HasAuthoredValue())
        self.assertAlmostEqual(attr.Get(), 0.03)

        if USD_HAS_LIMITS:
            hard = attr.GetHardLimits()
            self.assertTrue(hard.IsValid())
            self.assertAlmostEqual(hard.GetMinimum(), 0.0)
            self.assertIsNone(hard.GetMaximum())

    def test_curves_twist_damping(self):
        self.assertFalse(CurvesDeformableMaterialAPI(self.material).GetCurvesTwistDampingAttr())

        attr = CurvesDeformableMaterialAPI.Apply(self.material).GetCurvesTwistDampingAttr()
        self.assertTrue(attr)
        self.assertFalse(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), -math.inf)

        success = attr.Set(0.04)
        self.assertTrue(success)
        self.assertTrue(attr.HasAuthoredValue())
        self.assertAlmostEqual(attr.Get(), 0.04)

        if USD_HAS_LIMITS:
            hard = attr.GetHardLimits()
            self.assertTrue(hard.IsValid())
            self.assertAlmostEqual(hard.GetMinimum(), 0.0)
            self.assertIsNone(hard.GetMaximum())


class TestNewtonVbdCurvesMaterialAPI(unittest.TestCase):
    def setUp(self):
        self.stage: Usd.Stage = Usd.Stage.CreateInMemory()
        self.material = UsdShade.Material.Define(self.stage, "/CableMaterial").GetPrim()

    def test_api_registered(self):
        plug_type = Plug.Registry().FindTypeByName("NewtonVbdCurvesMaterialAPI")
        self.assertEqual(plug_type.typeName, "NewtonVbdCurvesMaterialAPI")
        schema_type = Usd.SchemaRegistry().GetSchemaTypeName("NewtonVbdCurvesMaterialAPI")
        self.assertEqual(schema_type, Tokens.NewtonVbdCurvesMaterialAPI)

    def test_experimental_doc(self):
        prim_def = Usd.SchemaRegistry().FindAppliedAPIPrimDefinition(Tokens.NewtonVbdCurvesMaterialAPI)
        brief = prim_def.GetDocumentation()
        self.assertFalse(brief.startswith("EXPERIMENTAL:"))
        self.assertIn(f"`{Tokens.NewtonVbdCurvesMaterialAPI}`", brief)
        self.assertIn("This schema is experimental.", VbdCurvesMaterialAPI.__doc__)
        self.assertIn("PhysicsMaterialAPI", VbdCurvesMaterialAPI.__doc__)

    def test_api_application(self):
        self.assertFalse(self.material.HasAPI(Tokens.NewtonVbdCurvesMaterialAPI))
        material = VbdCurvesMaterialAPI.Apply(self.material)
        self.assertTrue(material)
        self.assertTrue(self.material.HasAPI(UsdPhysics.MaterialAPI))
        self.assertTrue(self.material.HasAPI(Tokens.NewtonVbdCurvesMaterialAPI))
        self.assertFalse(self.material.HasAPI(Tokens.NewtonCurvesDeformableMaterialAPI))

        expected = (
            Tokens.newtonVbdRodRelaxationTime,
            Tokens.newtonVbdRodBendRelaxationRatio,
            Tokens.newtonVbdRodTwistRelaxationRatio,
            Tokens.newtonVbdRodStretchRelaxationRatio,
        )
        for attr in (
            material.GetVbdRodRelaxationTimeAttr(),
            material.GetVbdRodBendRelaxationRatioAttr(),
            material.GetVbdRodTwistRelaxationRatioAttr(),
            material.GetVbdRodStretchRelaxationRatioAttr(),
        ):
            self.assertTrue(attr, attr.GetName())
        self.assertCountEqual([name for name in self.material.GetPropertyNames() if name.startswith("newton:vbd:rod:")], expected)

    def test_api_limitations(self):
        prim = UsdGeom.Xform.Define(self.stage, "/NotMaterial").GetPrim()
        self.assertFalse(VbdCurvesMaterialAPI.CanApply(prim))
        self.assertTrue(VbdCurvesMaterialAPI.CanApply(self.material))

    def check_relaxation_coefficient(self, getter) -> None:
        zero = Gf.Vec4f(0.0)
        value = Gf.Vec4f(1.0, 0.5, 0.0, 0.0)
        self.assertFalse(getter(VbdCurvesMaterialAPI(self.material)))

        attr = getter(VbdCurvesMaterialAPI.Apply(self.material))
        self.assertTrue(attr)
        self.assertEqual(attr.GetTypeName(), Sdf.ValueTypeNames.Float4)
        self.assertEqual(attr.GetVariability(), Sdf.VariabilityUniform)
        self.assertFalse(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), zero)

        self.assertTrue(attr.Set(value))
        self.assertTrue(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), value)

        if USD_HAS_LIMITS:
            hard = attr.GetHardLimits()
            self.assertTrue(hard.IsValid())
            self.assertEqual(hard.GetMinimum(), zero)
            self.assertIsNone(hard.GetMaximum())

        attr.Clear()
        self.assertFalse(attr.HasAuthoredValue())
        self.assertEqual(attr.Get(), zero)

    def test_curves_relaxation_time(self):
        """Author per-branch relaxation times with nonnegative hard limits."""
        self.check_relaxation_coefficient(VbdCurvesMaterialAPI.GetVbdRodRelaxationTimeAttr)

    def test_curves_bend_relaxation_ratio(self):
        """Author per-branch bend stiffness ratios with nonnegative hard limits."""
        self.check_relaxation_coefficient(VbdCurvesMaterialAPI.GetVbdRodBendRelaxationRatioAttr)

    def test_curves_twist_relaxation_ratio(self):
        """Author per-branch twist stiffness ratios with nonnegative hard limits."""
        self.check_relaxation_coefficient(VbdCurvesMaterialAPI.GetVbdRodTwistRelaxationRatioAttr)

    def test_curves_stretch_relaxation_ratio(self):
        """Author per-branch stretch stiffness ratios with nonnegative hard limits."""
        self.check_relaxation_coefficient(VbdCurvesMaterialAPI.GetVbdRodStretchRelaxationRatioAttr)


if __name__ == "__main__":
    unittest.main()
