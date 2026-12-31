# Writing examples for lecture notes

These examples use illustrative models. Adapt them to the course and its notation. Use the examples as editorial guidance and leave the editing labels out of student prose.

## Begin with the observation

**Before** — Two interactive models introduce the wavefield and the boundary conditions.

**After** — A hammer strikes the ground. A geophone 36 m away records a faint first arrival followed by a much stronger vibration. How can one impact produce several arrivals at the same receiver?

Introduce the wavefield viewer when students can compare a trace with the motion that produced it. If an earlier draft included a steel plate, check that later questions still refer to the source in the revised example.

## Introduce a family before its members

**Before** — Rayleigh waves have elliptical particle motion. Love waves have transverse particle motion.

**After** — Surface waves travel along the ground, with much of their energy concentrated near the surface. Two common types differ in how the ground moves. In a Rayleigh wave, a particle near the surface typically traces an ellipse in a vertical plane. In a Love wave, the particle moves horizontally from side to side, perpendicular to the direction of travel.

## Give the reader a reference direction

**Before** — Always measure incidence from the normal. Tilt the incident ray to change the angle.

**After** — The angle of incidence is the angle between the incoming ray and a line perpendicular to the boundary at the point of contact. This line is called the normal. At a horizontal boundary, a vertically incident ray makes an angle of zero degrees with the normal. If the ray tilts away from vertical, the angle increases.

Use “the direction in which the instrument measures motion” when students have yet to learn the term “sensitive axis.” A sketch of the boundary, normal and incoming ray makes the convention visible.

## Let an observation motivate the next mechanism

**Before** — Amplitude decreases with distance. Intrinsic attenuation also reduces amplitude.

**After** — For a spherical wave in a uniform, lossless medium, doubling the distance from the source halves the amplitude. The pulse retains its shape. A distant receiver may also record a broader pulse with less high-frequency energy relative to low-frequency energy. Geometrical spreading alone cannot account for that change in shape. One explanation is preferential absorption of higher frequencies.

## Keep applications visible and derivations optional

**Before** — Differentiate the travel time with respect to the crossing position to obtain the relation between angles.

**After** — Snell’s law relates the direction of a transmitted wave to its direction of incidence. Let $\theta_1$ and $\theta_2$ be the two angles measured from the normal, and let $V_1$ and $V_2$ be the corresponding speeds in meters per second.

$$
\frac{\sin\theta_1}{V_1}=\frac{\sin\theta_2}{V_2}.
$$

For an obliquely incident wave entering a faster layer, the transmitted ray bends away from the normal as long as a transmitted ray exists. In a two-layer model with speeds of 600 and 1,800 m/s and an incidence angle of 15°, the transmitted angle is $\sin^{-1}(3\sin 15^\circ)\approx 51^\circ$.

<details>
<summary>How does Fermat’s principle lead to Snell’s law?</summary>

In uniform layers separated by a horizontal boundary, the transmitted ray follows the path of minimum travel time. Let the source and receiver lie on opposite sides, at distances $h_1$ and $h_2$ from the boundary. Their horizontal separation is $L$. If the ray crosses a horizontal distance $x$ from the source, its travel time is

$$
t(x)=\frac{\sqrt{h_1^2+x^2}}{V_1}+\frac{\sqrt{h_2^2+(L-x)^2}}{V_2}.
$$

The slope of this curve vanishes at the minimum. Differentiation gives

$$
0=\frac{x}{V_1\sqrt{h_1^2+x^2}}-\frac{L-x}{V_2\sqrt{h_2^2+(L-x)^2}}.
$$

In each ray triangle, the horizontal distance divided by the ray length is the sine of the angle from the vertical. Substitution gives $\sin\theta_1/V_1=\sin\theta_2/V_2$.

</details>

In Notion, use the question as the native toggle title and nest the derivation inside. Keep the worked example above it.

## Connect the panels

**Before** — The upper plot shows two paths. The lower plot shows travel time.

**After** — The green dot marks where the fastest ray crosses the boundary. Directly below it, the green dot at the bottom of the travel-time curve identifies the same crossing position. The blue dots mark the trial path and its travel time.

Use these words only after checking the rendered plots. Preserve the same labels, units and markers in linked demonstrations. If color is unavailable, students should still be able to identify the minimum by its position.
