# Proposition and implementation correspondence

Source inspected: original AHCD/HIJJA final shard code, HMBD code, corruption-analysis notebooks, and AHAWP Regular18 fold architecture. The normalized Laplacian and symmetric second-difference implementation use the same algebraic structure. The following is a source-level verification, not a certification of all machine-arithmetic inputs.

| Assumption | Implementation mapping |
|---|---|
| Positive uniform scale and additive global offset + spatial plane on a fixed grid | planar_field / exact-planar evaluation: affine field added directly to already-preprocessed tensor. Do not clip, quantize, resize, pad input again, or apply other preprocessing after transform. |
| Symmetric stencils, full support | HybridPlanarScale: valid unfold with padding=0, pairs index i with K-1-i. NormalizedLaplacian: valid five-point convolution padding=0. |
| Homogeneous normalization | sigma_local and sigma_global are mean absolute values; sigma_eff=max(local,alpha*global). Alpha is positive and fixed at inference. Laplacian mean absolute scale is homogeneous. No fixed epsilon is added to either scale. |
| Exact zero branch | torch.where(scale>0,scale,ones_like(scale)), likewise for sigma_eff. In exact arithmetic a zero numerator remains zero; reliability is zero there. |
| Padding after invariant operations | F.pad on normalized features or reliability, not on the transformed raw field. |
| Gate and downstream network deterministic | Eval mode and fixed checkpoint; gate inputs are probabilities, margins, JS, and invariant reliability. The JS clamp operates on already-invariant probabilities, not on raw stencil normalizers. |
| Exact fallback | torch.where(mask[:,None],zp,za) (same anchor logits). Revised AHAWP inference asserts rejected logits are exactly equal on clean and all stress views. |

For nonzero scales the numerator and denominator multiply by the same positive scalar; for zero scales the exact-zero case is preserved. Thus the ideal real-arithmetic representation is invariant. Exact cancellation is not promised in floating point, especially near zero, under low precision, or when the gate score is near threshold. Clipping, rounding, interpolation and acquisition-dependent preprocessing can invalidate the nuisance relation. The guarantee is at the model input tensor only, not at arbitrary raw-image acquisition or preprocessing.

Existing canonical numerical CSVs (preserved in reproducibility/canonical_ahcd_hijja/) show zero observed final prediction and gate-decision flips on AHCD and HIJJA for the reported float32 conditions; maximum G-HSPAIN probability deviations 7.57e-6 and 1.794e-5, gate-score deviations 1.082e-5 and 1.457e-5 respectively. HMBD printed numerical audit shows zero observed prediction/gate flips and max probability deviation about 1.2e-5. These are finite audits, not a proof of universal numerical invariance.

check_exact_stencils.py tests the algebra in rational arithmetic (including constant or planar degenerate inputs) independently of actual Torch. The revised fold notebooks additionally report actual post-training float32 test-writer perturbation deviations and prediction/gate flip counts, plus synthetic dyadic-grid float32/float64 front-end checks. Preserve failures; do not choose seeds or revise thresholds to hide them. No new Torch execution was possible in the current environment.
