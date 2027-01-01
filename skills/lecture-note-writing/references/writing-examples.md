# Writing examples for lecture notes

These examples use illustrative models. Adapt them to the course and its notation. Use the examples as editorial guidance and leave the editing labels out of student prose.

## Begin with the observation

**Before** — Two interactive models introduce the wavefield and the boundary conditions.

**After** — A hammer strikes the ground. A nearby geophone records a faint first arrival followed by a much stronger vibration. How can one impact produce several arrivals at the same receiver?

Introduce the wavefield viewer when students can compare a trace with the motion that produced it. If an earlier draft included a steel plate, check that later questions still refer to the source in the revised example.

## Use a number where the student needs it

**Before** — When the wave reaches a receiver 36 m from the hammer, the soil beneath the instrument moves.

**After** — A seismic receiver converts ground motion, deformation or a pressure change into a signal we can record. Two receivers at the same location can produce different traces because they measure different quantities.

The offset has no bearing on what a receiver measures. Bring it back when identifying a particular trace or calculating a travel time.

**Worked example** — The direct wave covers the 36 m from source to receiver at 600 m/s. The travel time is 36/600 s, or 60 ms. A second arrival predicted only a few milliseconds earlier may overlap the direct pulse.

## Choose precision to match the question

**Before** — A weight drop releases 981 J.

**For a comparison** — A small weight drop can deliver roughly a kilojoule of energy at impact. Only a fraction travels into the ground as seismic waves.

**For a calculation** — A 100 kg mass falls 1 m. Its loss of gravitational potential energy is about 100 × 9.8 × 1 = 980 J. Doubling the drop height doubles the available energy.

Use a range such as “hundreds of joules to a few kilojoules” only when the source data support the range. An isolated measurement cannot establish it. Retain significant differences in worked comparisons, even if rounding would make a table shorter.

## Give the parent section a purpose

**Before** — The heading “Collecting seismic data” leads straight to “Sources” and then “A sledgehammer strikes a plate.”

**After** — Under “Collecting seismic data” the reader first encounters the field problem.

> A buried channel crosses a field beside a busy road. We want to trace its base from the surface. Whether we can recognize a reflection from the channel depends on the waves we send into the ground, the motion our instruments record and where we place them.

Under “Sources” the reader learns why control over timing matters.

> A seismic source is a natural event or a human activity that generates waves in the ground. To estimate the depth of the channel from a reflection, we need to know how long the wave traveled. A crew can time its own hammer blow precisely. Passing trucks also shake the ground, but the crew has much less control over when and where those vibrations begin.

The hammer can now be described in detail. The parent paragraph and the subsection have different jobs, so neither repeats the other.

## Carry the observation into the next topic

**Before** — The source releases energy into the ground. A geophone has a mass suspended by a spring.

**After** — A hammer blow sends waves through the field. When the reflection returns to the surface, it moves the ground beneath our feet. A seismic receiver converts that small motion into a signal we can record. One common receiver on land is a geophone. Its case moves with the ground while a suspended mass initially lags behind.

The change of topic is clear even with the heading “Receivers” removed. The first sentence after a table of source energies could pick up the same hammer blow.

## Introduce complementary principles together

**Before** — Each point on a wavefront acts as a source. Fermat’s principle concerns travel time.

**After** — A wave crosses a boundary at an oblique angle and bends as it enters a faster layer. We can describe the change in direction in two ways. Huygens’ principle lets us construct the next wavefront as parts of the wave enter the faster layer at different times. Fermat’s principle lets us find the ray between a particular source and receiver by comparing the travel times of nearby paths.

Develop each principle after this shared introduction. A student can now explain why the two belong together.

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

## Move from a graph to a calculation

**Before** — The graph shows position versus time. The forward difference is given by a formula.

**After** — On a position graph, the slope of the tangent gives the cart’s velocity at a particular instant. A camera gives us a position only once per frame. We can estimate the initial velocity from the slope of the line joining the first two points. This is a forward difference approximation.

A short opening can carry the previous result into a new topic without a recap. The equation can now give the slope a precise form.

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
