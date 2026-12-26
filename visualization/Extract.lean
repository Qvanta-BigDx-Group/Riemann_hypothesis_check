import Main

/- Qvanta Group. Adapted from the dependency traversal in Qvanta's Erdős
   visualization. Only the five result terms seed the traversal. Mathlib
   constants form a boundary. Do not recursively unfold their dependencies. -/
open Lean

namespace ProofAnatomy

def homeModule (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some i => env.header.moduleNames[i.toNat]!
  | none => .anonymous

def localModule (m : Name) : Bool :=
  m == `Main || m == `Statements || (`Lib).isPrefixOf m || (`New).isPrefixOf m

def hidden (env : Environment) (n : Name) : Bool :=
  isAuxRecursor env n || isNoConfusion env n || n.isInternalDetail ||
  (n.isInternal && (privateToUserName? n).isNone)

def dependencies (env : Environment) (c : Name) : NameSet := Id.run do
  let mut found : NameSet := {}
  let mut seen : NameSet := {}
  let mut todo := match env.find? c with
    | some ci => ci.getUsedConstantsAsSet.toArray
    | none => #[]
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if n == c || seen.contains n then continue
    seen := seen.insert n
    let m := homeModule env n
    if localModule m && hidden env n then
      if let some ci := env.find? n then todo := todo ++ ci.getUsedConstantsAsSet.toArray
    else if localModule m || (`Mathlib).isPrefixOf m then
      found := found.insert n
  return found

set_option maxHeartbeats 0 in
#eval show CoreM Unit from do
  let env ← getEnv
  let mut todo := #[`riemannHypothesis, `riemannZeta_eq_zero_re, `LFunction_ne_zero_of_half_lt_re, `LFunction_eq_zero_re, `LFunction_eq_zero_re_of_isPrimitive]
  let mut seen : NameSet := {}
  let path := (← IO.getEnv "GRH_GRAPH_OUTPUT").getD "declarations.jsonl"
  let out ← IO.FS.Handle.mk path .write
  while h : todo.size > 0 do
    let n := todo.back
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let m := homeModule env n
    let some ci := env.find? n | throwError "Missing declaration {n}"
    let ds := if localModule m then (dependencies env n).toArray else #[]
    let kind := match ci with
      | .thmInfo _ => "theorem"
      | .defnInfo _ => "definition"
      | .inductInfo _ => "inductive"
      | .ctorInfo _ => "constructor"
      | .axiomInfo _ => "axiom"
      | .opaqueInfo _ => "opaque"
      | _ => "other"
    let r ← findDeclarationRanges? n
    let (a, b) := match r with
      | some r => (r.range.pos.line, r.range.endPos.line)
      | none => (0, 0)
    let row := Json.arr #[toJson n.toString, toJson m.toString, toJson kind,
      toJson a, toJson b, toJson (ds.map (·.toString))]
    out.putStrLn row.compress
    todo := todo ++ ds
  out.flush

end ProofAnatomy
