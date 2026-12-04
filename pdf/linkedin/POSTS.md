# LinkedIn post text: Microscopy & Characterization series

Each post: paste the text, attach the matching PDF, and use the document title given.

---

## Part 1: Optical microscopy
**PDF:** `microscopy-1-optical.pdf`
**Document title:** Optical microscopy in 6 slides · Microscopy & Characterization 1/7

Every materials lab starts with the same instrument: the light microscope.

It looks simple, but it tells you a lot. Polish a metal to a mirror, etch it with a mild acid, and the grain boundaries are attacked first. Under the microscope, flat grains reflect the light straight back and look bright. The etched grooves scatter it away and look dark. The result is a map of the microstructure: grain size, phases such as ferrite and pearlite, inclusions.

Its limit is physics, not the instrument. Diffraction blurs anything smaller than about 0.2 µm. To go further, we need something with a much shorter wavelength than light… electrons.

This is part 1 of a 7-part series on how we actually see inside materials: optical, SEM, SE vs BSE, EDS, EBSD, TEM and XRD.

What was the first micrograph you remember taking?

#MaterialsScience #Metallography #Microscopy #Metallurgy #Engineering

---

## Part 2: SEM
**PDF:** `microscopy-2-sem.pdf`
**Document title:** How an SEM works · Microscopy & Characterization 2/7

What if we image with electrons instead of light?

That is the idea behind the scanning electron microscope (SEM), the workhorse of materials characterization:

→ an electron gun emits electrons, accelerated by 1–30 kV
→ magnetic lenses focus them into a spot a few nanometres wide
→ scan coils sweep the spot across the sample, line by line
→ a detector measures the signal at each point, and each point becomes one pixel

Because electrons have a far shorter wavelength than visible light, a modern SEM with a field-emission gun reaches about 1 nm resolution, with a depth of field that makes surfaces look almost three-dimensional.

The slides walk through the column step by step.

Part 2 of 7 · Microscopy & Characterization

#SEM #ElectronMicroscopy #MaterialsScience #Characterization #Nanotechnology

---

## Part 3: SE vs BSE
**PDF:** `microscopy-3-sevsbse.pdf`
**Document title:** SE vs BSE imaging · Microscopy & Characterization 3/7

Same spot on the sample. Two completely different images. Why?

When the beam enters the sample, electrons scatter inside a pear-shaped interaction volume, often around a micrometre deep. Two signals come out:

🟢 Secondary electrons (SE): low-energy electrons that can only escape from the top few nanometres. Slopes and edges release more of them, so SE images show topography.

🟠 Backscattered electrons (BSE): beam electrons bounced back by atomic nuclei. Heavier nuclei send many more back, so heavy phases look bright and light phases look dark. BSE images show composition contrast.

A simple rule of thumb:
SE → what shape is it?
BSE → what is it made of?

Which one do you use most in your work?

Part 3 of 7 · Microscopy & Characterization

#SEM #ElectronMicroscopy #MaterialsScience #FailureAnalysis #Characterization

---

## Part 4: EDS
**PDF:** `microscopy-4-eds.pdf`
**Document title:** EDS chemical analysis · Microscopy & Characterization 4/7

Your SEM can also tell you which elements are in the sample. Here is how.

A beam electron knocks out an electron from an inner (K) shell. An electron from the L shell drops into the hole and releases the energy difference as an X-ray. That energy is set by the atom's own shells, so it is a fingerprint of the element: Cr Kα at 5.41 keV, Fe Kα at 6.40 keV, Ni Kα at 7.48 keV.

The EDS detector sorts the X-rays by energy into a spectrum. Scan the beam and you get element maps.

Worth knowing the limits before trusting the numbers:
• detection limit around 0.1 wt% at best
• spatial resolution around 1 µm (the interaction volume, not the beam size)
• H, He and Li cannot be detected

Fast, versatile and everywhere, but not a trace or light-element technique.

Part 4 of 7 · Microscopy & Characterization

#EDS #EDX #SEM #MaterialsScience #Characterization #Metallurgy

---

## Part 5: EBSD
**PDF:** `microscopy-5-ebsd.pdf`
**Document title:** EBSD explained · Microscopy & Characterization 5/7

Every grain in a metal is a crystal. But which way is each one pointing?

EBSD (electron backscatter diffraction) answers that, inside the SEM:
→ tilt the sample to 70° towards a phosphor screen
→ backscattered electrons diffract on the crystal planes and draw bands: a Kikuchi pattern
→ software indexes the bands and computes the crystal orientation at that point
→ repeat point by point to build an orientation map

From a single map you get grain size, texture, grain boundary types, phase distribution and local strain. It is the crystallography behind the microstructure, and the link between processing and properties.

Part 5 of 7 · Microscopy & Characterization

#EBSD #Crystallography #MaterialsScience #SEM #Texture #Metallurgy

---

## Part 6: TEM
**PDF:** `microscopy-6-tem.pdf`
**Document title:** The TEM in 6 slides · Microscopy & Characterization 6/7

What if the electrons go through the sample instead of bouncing off it?

That is the transmission electron microscope (TEM). Electrons accelerated to 100–300 kV pass through a foil only about 100 nm thick, roughly 700 times thinner than a human hair, and lenses below the sample form the image.

What it shows:
• dislocations, fine precipitates and grain boundaries, far below what the SEM can resolve
• in high-resolution mode, the rows of atoms themselves (the best instruments resolve below 0.1 nm)
• in diffraction mode, a spot pattern that reveals crystal structure and orientation of a tiny area

The price: careful, sometimes painful sample preparation, and a very small area analysed.

TEM users, what is your preferred preparation method: electropolishing or FIB?

Part 6 of 7 · Microscopy & Characterization

#TEM #ElectronMicroscopy #MaterialsScience #Nanotechnology #Dislocations

---

## Part 7: XRD
**PDF:** `microscopy-7-xrd.pdf`
**Document title:** X-ray diffraction explained · Microscopy & Characterization 7/7

Microscopes show you a small area. X-ray diffraction tells you about the whole volume.

X-rays reflected from neighbouring atomic planes travel an extra path of 2d sin θ. Only when that equals a whole number of wavelengths do they reinforce: Bragg's law, nλ = 2d sin θ.

Sweep the angle, record the intensity, and peaks appear at the angles set by the crystal structure. Ferrite (BCC iron) and austenite (FCC iron) give different peak sets, so every phase has its own fingerprint.

And the peaks carry more information:
→ peak position shift → lattice strain and residual stress
→ peak width → crystallite size (Scherrer) and microstrain

That completes the series. Thank you for following along. Which technique should I cover in more depth next?

Part 7 of 7 · Microscopy & Characterization

#XRD #XRayDiffraction #Crystallography #MaterialsScience #ResidualStress
