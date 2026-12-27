import Mathlib

/-!
# Speed settings

The first three settings of this file make instance search and `simp` faster in all files of the
development. They add no axiom, and no proof relies on them. The last section restores `simp`
attributes that proofs do rely on.
-/

-- Instance search tries these instances late (the default priority is 1000). Tried early,
-- they start long searches that fail.
attribute [instance 20] MonTypeEquivalenceMon.monMonoid
  CommMonTypeEquivalenceCommMon.commMonCommMonoid GrpTypeEquivalenceGrp.grpGroup
  IsPurelyInseparable.isIntegral NonUnitalNonAssocSemiring.toAddCommMonoid
  IsDedekindDomain.toIsDomain SetLike.GradeZero.instCommSemiring SetLike.GradeZero.instMonoid
  SetLike.GradeZero.instSemiring SetLike.GradeZero.instRing SetLike.GradeZero.instCommRing
  SetLike.GradeZero.instCommMonoid MulSemiringAction.toDistribMulAction AddQuantale.instAddLeftMono
  AddQuantale.instAddRightMono LieAdmissibleAlgebra.toModule RightPreLieAlgebra.toModule
  LeftPreLieAlgebra.toModule LieAlgebra.toModule LieRing.toAddCommGroup
  Action.FintypeCat.instMulActionObjFiniteOf NonarchimedeanRing.toIsTopologicalRing
  NonarchimedeanAddGroup.toIsTopologicalAddGroup LieRinehartAlgebra.toIsScalarTower
  GroupConeClass.toSubmonoidClass IsAffineAddMonoid.toHasUniqueDiv IsAffineAddMonoid.toIsAddFG
  instNontrivialOfCharZero MeasureTheory.instSFiniteOfCountable
  CategoryTheory.Limits.instHasProductsOfShapeOfHasCountableProductsOfCountable
  CategoryTheory.Limits.instHasCoproductsOfShapeOfHasCountableCoproductsOfCountable
  Torsor.toMulAction GradedMonoid.GradeZero.smul Prod.distribMulAction Prod.instStarModule
  PerfectField.ofFinite littleWedderburn BooleanRing.toRing BooleanRing.toCommRing
  FunLike.toDecidableEq
  Module.free_of_finite_type_torsion_free' IsOrderedCancelAddMonoid.toIsCancelAdd
  instIsLeftCancelAddOfAddLeftReflectLE instSMulZeroClass NonUnitalAlgSemiHomClass.toMulHomClass
  NonUnitalAlgSemiHomClass.toDistribMulActionSemiHomClass CoalgHomClass.toSemilinearMapClass
  RingHomClass.toLinearMapClassNNRat RingHomClass.toLinearMapClassRat
  SemilinearMapClass.toAddHomClass CentroidHomClass.toAddMonoidHomClass BialgHomClass.toAlgHomClass
  MonoidWithZeroHomClass.toZeroHomClass Function.locallyCompactSpace IsAlgClosure.isAlgebraic
  IsPurelyInseparable.normal Quantale.instMulRightMono Quantale.instMulLeftMono
  NonUnitalNonAssocRing.toAddCommGroup CategoryTheory.CountableCategory.countableObj
  CStarAlgebra.instPosPart AddCommMonoidWithOne.toAddCommMonoid BialgHomClass.toMonoidHomClass
  ProperSMul.toContinuousSMul LieAdmissibleRing.toNonUnitalNonAssocRing
  IsValuativeTopology.instIsTopologicalAddGroup SemilinearIsometryClass.toSemilinearMapClass
  AlexandrovDiscrete.toLocallyCompactSpace Valuation.HasExtension.instIsScalarTower_valuationSubring
  OreLocalization.instDistribMulActionOfIsScalarTower Pi.starRing'
  CompletePartialOrder.toPartialOrder Valued.toUniformSpace TotallySeparatedSpace.t2Space
  Lean.Grind.OrderedRing.instIsCharPOfNatNatOfLawfulOrderLT Prod.continuousSMul Prod.isCentralScalar
  Prod.distribSMul Prod.smulZeroClass Prod.continuousConstSMul
  IsSemitopologicalSemiring.toContinuousAdd IsSemitopologicalSemiring.toSeparatelyContinuousMul
  CategoryTheory.Limits.hasColimitsOfShape_discrete Algebra.IsAlgebraic.isIntegral

-- These lemmas leave the default `simp` set of every importing file. They match very many terms
-- and then fail on a side condition. Tagging a lemma in both directions erases both, and, unlike
-- `attribute [-simp]`, the effect passes to importers. The reversed tags last one command only,
-- so the warning about their head symbols does not apply.
set_option warning.simp.varHead false in
attribute [simp ←, simp] Matrix.conjTranspose_eq_transpose_of_trivial MonoidHom.CompTriple.comp_eq
  LinearMap.identityMapOfZeroModuleIsZero LowerAdjoint.closure_le_closed_iff_le smul_left_cancel_iff mul_cancel_left_mem_nonZeroDivisors IsAddKleinFour.card_four'
  MeasureTheory.lintegral_of_isEmpty Nat.card_eq_zero_of_infinite
  IsRegular.smul_eq_zero_iff_right
  Unitary.star_mul_self_of_mem Representation.isTrivial_def inv_mul_cancel_of_invertible bot_eq_one'
  EmbeddingLike.map_eq_one_iff Submodule.smul_coe_torsionBy Valuation.IsUniformizer.val star_trivial
  SetLike.GradeZero.coe_ofNat Associates.coe_unit_eq_one inv_mul_cancel_comm_assoc nsmul_eq_zero_iff
  SetLike.GradeZero.coe_mul RingHomCompTriple.comp_eq Finset.Ioc_eq_empty_of_le Finset.univ_eq_empty
  IsRegular.smul_right_inj IsAddKleinFour.card_four RootPairing.indexNeg_neg BooleanRing.mul_add_mul
  Submodule.smul_mem_iff' IsKleinFour.card_four' Nat.sub_eq_zero_of_le IsUnit.inv_mul_cancel
  IsUnit.mul_inv_cancel GroupWithZero.dvd_iff Ring.inverse_non_unit ciSup_of_not_bddAbove tsum_empty
  inv_mul_cancel_comm mul_inv_cancel_comm Set.iInter_of_empty CharP.cast_eq_zero IsEmpty.exists_iff
  IsMin.finsetIio_eq Set.Icc_eq_empty RCLike.star_def map_one_eq_zero inf_of_le_right inf_of_le_left
  FunLike.coe_mul Nat.card_unique map_inv_eq_map map_neg_eq_map nhds_discrete smul_left_inj norm_map
  RKHS.coe_smul tsum_comp_neg Nat.sub_self conj_trivial bot_eq_zero'

/-- An algebra homomorphism from a ring homomorphism that commutes with the structure maps. (The
anonymous constructor of `AlgHom` also asks for `map_smul'`.) -/
abbrev New.algHomMk {R A B : Type*} [CommSemiring R] [Semiring A] [Semiring B] [Algebra R A]
    [Algebra R B] (f : A →+* B) (h : ∀ r : R, f (algebraMap R A r) = algebraMap R B r) :
    A →ₐ[R] B :=
  { f with commutes' := h }

/-- A synonym of `IsEmpty` about which `simp` knows nothing. -/
def New.IsVoid : Sort* → Prop := IsEmpty

/-- Many `simp` lemmas have a hypothesis `[IsEmpty α]`. When instance search does not find it,
`simp` tries to prove it. This lemma ends the attempt at once. -/
@[simp 1001]
lemma New.isEmpty_iff_isVoid (α : Sort*) : IsEmpty α ↔ IsVoid α := .rfl

/-! ## Simp attributes of the previous Mathlib

Mathlib v4.37.1 no longer marks the following lemmas `simp`. The development was written with an
earlier Mathlib in which they were, so the attribute is restored here. Unlike the settings above,
proofs do rely on this list. An attribute changes automation only: it adds no axiom. -/

attribute [simp] MvPolynomial.aeval_X_left_apply
  IsDedekindDomain.HeightOneSpectrum.ne_bot AddMonoidHom.mem_mrange AddMonoidHom.mem_range AddMonoidHom.toAddHom_coe
  AlgHom.mem_fieldRange AlgHom.mem_range AlgHom.toFun_eq_coe Complex.conjCAE_toLinearMap
  ContinuousMap.curry_nsmul_apply ContinuousMap.curry_zsmul_apply ContinuousMap.restrict_apply_mk
  ENNReal.ofNNReal_add_natCast ENNReal.ofNNReal_natCast_add Equiv.Perm.sigmaCongrRight_refl
  Equiv.Perm.subtypePermOfFintype_apply Equiv.coe_fn_symm_mk Equiv.coe_toEmbedding
  Equiv.optionEquivSumPUnit_coe Fin.divNat_mkDivMod_modNat Finset.compl_inter
  Finset.compl_union Finset.disjoint_union_left Finset.disjoint_union_right Finset.empty_inter
  Finset.empty_union Finset.inter_compl Finset.inter_empty Finset.inter_eq_left
  Finset.inter_eq_right Finset.inter_left_idem Finset.inter_sdiff_self Finset.inter_self
  Finset.inter_singleton_of_mem Finset.inter_subset_left Finset.inter_subset_right
  Finset.inter_union_self Finset.inter_univ Finset.left_eq_union Finset.right_eq_union
  Finset.sdiff_inter_self Finset.sdiff_inter_self_left Finset.sdiff_inter_self_right
  Finset.sdiff_union_self_eq_union Finset.setOfPred_mem Finset.singleton_inter_of_mem
  Finset.subset_union_left Finset.subset_union_right Finset.union_compl Finset.union_empty
  Finset.union_eq_left Finset.union_eq_right Finset.union_inter_cancel_left
  Finset.union_inter_cancel_right Finset.union_left_idem Finset.union_sdiff_self_eq_union
  Finset.univ_inter Finsupp.sum_attach_index HomologicalComplex.nsmul_f_apply
  HomologicalComplex.zero_f_apply HomologicalComplex.zsmul_f_apply Ideal.Quotient.factorₐ_apply_mk
  Ideal.Quotient.mkₐ_eq_mk Ideal.add_eq_sup Ideal.coe_restrictScalars Ideal.coe_smul_primesOver_mk
  Ideal.comap_symm Ideal.map_symm Ideal.zero_eq_bot IntermediateField.algebraMap_extendRightEquiv
  IntermediateField.coe_algebraMap_apply IntermediateField.coe_toSubfield
  IntermediateField.extendRight.algebraMap_extendRightEquiv'
  IntermediateField.finrank_eq_finrank_subalgebra IntermediateField.rank_eq_rank_subalgebra
  LinearMap.IsSymmetric.clm_adjoint_eq LinearMap.mem_range LinearMap.toFun_eq_coe
  LinearMap.toPerfPair_apply Matrix.GLPos.coe_neg_apply Matrix.GeneralLinearGroup.toLin_apply
  Matrix.UnitaryGroup.mul_val Matrix.UnitaryGroup.one_val Matrix.cons_transpose
  Matrix.head_transpose Matrix.kroneckerTMul_apply Matrix.kronecker_apply Matrix.mulVecLin_apply
  Matrix.of_symm_apply Matrix.tail_transpose Matrix.toBlock_apply Matrix.vecMulLinear_apply
  Module.End.Eigenvalues.mk_val Module.End.Eigenvalues.val_mk Module.IsTorsionBy.mk_smul
  MonoidHom.mem_mrange MonoidHom.mem_range MonoidHom.toMulHom_coe
  Polynomial.algebraMap_pi_self_eq_eval Polynomial.cardinalMk_eq_max
  Polynomial.coeff_monomial_same Polynomial.coeff_monomial_succ Polynomial.coeff_natCast_ite
  Polynomial.coeff_ofNat_succ Polynomial.coeff_ofNat_zero Polynomial.finsetSum_coeff
  Polynomial.toFinsuppIsoAlg_apply Polynomial.toFinsuppIsoLinear_apply
  Polynomial.toFinsuppIso_apply Polynomial.toFinsuppIso_symm_apply Rep.liftHomOfSurj_toLinearMap
  Rep.mkIso_hom_hom_apply Rep.mkIso_hom_hom_toLinearMap Rep.trivial_ρ_apply
  Representation.Equiv.coe_toLinearMap Representation.Equiv.toLinearMap_refl
  Representation.Equiv.toLinearMap_trans Representation.IntertwiningMap.mem_range
  Representation.coind_apply RingEquiv.toAddMonoidHom_refl' RingEquiv.toMonoidHom_refl'
  RingEquiv.toRingHom_refl' RingEquiv.toRingHom_trans' RingHom.mem_fieldRange RingHom.mem_range
  RingHom.mem_rangeS Set.compl_inter_self Set.compl_union Set.compl_union_self
  Set.disjoint_union_left Set.disjoint_union_right Set.empty_inter Set.empty_union
  Set.image_val_inter_self_left_eq_coe Set.image_val_inter_self_right_eq_coe
  Set.image_val_union_self_left_eq Set.image_val_union_self_right_eq Set.inter_compl_self
  Set.inter_empty Set.inter_eq_left Set.inter_eq_right Set.inter_sdiff_self Set.inter_self
  Set.inter_singleton_of_mem Set.inter_ssubset_left_iff Set.inter_ssubset_right_iff
  Set.inter_subset_left Set.inter_subset_right Set.inter_union_compl Set.inter_union_sdiff
  Set.inter_univ Set.left_eq_inter Set.mem_sep_iff Set.ofPred_top Set.right_eq_inter
  Set.sdiff_inter_self Set.sdiff_inter_self_eq_sdiff Set.sdiff_self_inter Set.sdiff_subset_iff
  Set.sdiff_union_inter Set.sdiff_union_self Set.sep_ofPred Set.singleton_inter_of_mem
  Set.ssubset_union_left_iff Set.ssubset_union_right_iff Set.subset_inter_iff
  Set.subset_union_left Set.subset_union_right Set.toENat_cardinalMk Set.union_compl_self
  Set.union_empty Set.union_eq_left Set.union_eq_right Set.union_sdiff_left Set.union_sdiff_right
  Set.union_sdiff_self Set.union_self Set.union_subset_iff Set.union_univ Set.univ_inter
  Set.univ_union Submodule.coe_projectionOntoL_apply Submodule.coe_smul_of_tower
  Submodule.coe_toAddSubgroup Submodule.factor_mk Submodule.torsionBy.mk_ideal_smul
  Submodule.torsionBySet.mk_smul TopologicalSpace.Opens.infLELeft_apply_mk
  TopologicalSpace.Opens.map_comp_obj' TopologicalSpace.Opens.map_comp_obj_unop
  TopologicalSpace.Opens.map_id_obj' TopologicalSpace.Opens.op_map_comp_obj Units.coe_neg_one
  coe_comp_nnnorm csSup_univ enorm_neg enorm_norm enorm_pos max_eq_one max_eq_zero nndist_add_left
  nndist_add_right nndist_neg_neg nndist_sub_left nndist_sub_right nndist_vadd nndist_zero_left
  nndist_zero_right nnnorm_abs_zsmul nnnorm_eq_zero nnnorm_natAbs_smul nnnorm_norm pi_nnnorm_const
  pow_apply_eq_iterate toReal_enorm
