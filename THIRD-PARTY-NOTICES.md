# Third-Party Notices — OTele

This tool is distributed as a single pre-built executable. It bundles the
third-party components listed below. Each component remains the property of
its respective copyright holders and is used under its own license, whose
full text is reproduced in this file.

**Owlsec LLC's own source code is the copyright of Owlsec LLC, all rights reserved until published, and is not covered by any of
the licenses below.** Those licenses apply only to the third-party components
named here.

- Tool binary: `OTele`
- SHA-256: `52d9281eebb734b2eb98293e5a0e9da36f0dd5777905c458aec756edc457b04b`
- Bundled interpreter: CPython 3.13 (PSF License)
- Generated: 2026-12-19
- Machine-readable inventory: see `SBOM.cdx.json` in this repository

## Components

| Component | Version | License |
|---|---|---|
| certifi | 2025.1.31 | MPL-2.0 |
| charset-normalizer | 3.4.2 | MIT |
| idna | 3.10 | BSD-3-Clause |
| NumPy (Debian python3-numpy) | 2.2.4+ds-1 | BSD-3-Clause |
| OpenCV (Debian python3-opencv) | 4.10.0+dfsg-5 | Apache-2.0 |
| requests | 2.32.3 | Apache-2.0 |
| urllib3 | 2.3.0 | MIT |
| CPython | 3.13 | PSF-2.0 |
| Python standard library | 3.13 | PSF-2.0 |

OpenCV is built from Debian 13 (`python3-opencv 4.10.0+dfsg-5`) linked against Debian's OpenSSL 3.5 (`libssl.so.3` / `libcrypto.so.3`, Apache-2.0). OpenSSL 1.1.1k and `libreadline.so.8` are not bundled.

Shared system libraries from Debian (for example `libssl.so.3`, `libz`, `libbz2`) are bundled unmodified by PyInstaller and are governed by their own licenses as shipped by the Debian project. Neither `libreadline` nor OpenSSL 1.1.1 is bundled.

---

## Full license texts

### certifi 2025.1.31

- Project: https://github.com/certifi/python-certifi
- Declared license: MPL-2.0

<details>
<summary><code>LICENSE</code></summary>

```text
This package contains a modified version of ca-bundle.crt:

ca-bundle.crt -- Bundle of CA Root Certificates

Certificate data from Mozilla as of: Thu Nov  3 19:04:19 2011#
This is a bundle of X.509 certificates of public Certificate Authorities
(CA). These were automatically extracted from Mozilla's root certificates
file (certdata.txt).  This file can be found in the mozilla source tree:
https://hg.mozilla.org/mozilla-central/file/tip/security/nss/lib/ckfw/builtins/certdata.txt
It contains the certificates in PEM format and therefore
can be directly used with curl / libcurl / php_curl, or with
an Apache+mod_ssl webserver for SSL client authentication.
Just configure this file as the SSLCACertificateFile.#

***** BEGIN LICENSE BLOCK *****
This Source Code Form is subject to the terms of the Mozilla Public License,
v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain
one at http://mozilla.org/MPL/2.0/.

***** END LICENSE BLOCK *****
@(#) $RCSfile: certdata.txt,v $ $Revision: 1.80 $ $Date: 2011/11/03 15:11:58 $
```

</details>

### charset-normalizer 3.4.2

- Declared license: MIT

<details>
<summary><code>LICENSE</code></summary>

```text
MIT License

Copyright (c) 2019 TAHRI Ahmed R.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>

### idna 3.10

- Project: https://github.com/kjd/idna
- Declared license: BSD-3-Clause

<details>
<summary><code>LICENSE.md</code></summary>

```text
BSD 3-Clause License

Copyright (c) 2013-2026, Kim Davies and contributors.
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED
TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF
LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

</details>

### NumPy (Debian python3-numpy) 2.2.4+ds-1

- Project: https://numpy.org
- Declared license: BSD-3-Clause

<details>
<summary><code>copyright</code></summary>

```text
Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: numpy
Upstream-Contact: NumPy Developers <numpy-dev@numpy.org>
Source: https://github.com/numpy/numpy
Files-Excluded:
 .gitattributes
 doc/source/_static/scipy-mathjax

Files: *
Copyright: 2005-2024, NumPy Developers <numpy-dev@numpy.org>
License: BSD-3-Clause

Files: debian/*
Copyright: 2010-2022, Sandro Tosi <morph@debian.org>
           2024, Timo Röhling <roehling@debian.org>
License: BSD-3-Clause

Files: numpy/_core/include/numpy/libdivide/*
Copyright: 2010-2019, ridiculous_fish <libdivide@ridiculousfish.com>
           2016-2019, Kim Walisch <kim.walisch@gmail.com>
License: Zlib

Files: numpy/_core/src/multiarray/dragon4.c
       numpy/_core/src/multiarray/dragon4.h
Copyright: 2014, Ryan Juckett
License: Expat

Files: numpy/_core/src/highway/*
Copyright: 2019-2024, Google LLC
License: Apache-2 or BSD-3-Clause

Files: numpy/_core/src/npysort/x86-simd-sort/*
Copyright: 2022-2023, Intel Corporation
           2021, Serge Sans Paille
License: BSD-3-Clause

Files: numpy/_core/src/umath/svml/*
Copyright: 2022-2023, Intel Corporation
License: BSD-3-Clause

Files: numpy/fft/pocketfft/*
Copyright: 2010-2022, Max Planck Society
           2019-2020, Peter Bell
	   2003-2007, Matteo Frigo (Massachusetts Institute of Technology)
	   2024, Tan Ping Liang
License: BSD-3-Clause

Files: numpy/linalg/lapack_lite/*
Copyright: 1992-2013, The University of Tennessee and The University of Tennessee Research Foundation
           2000-2013, The University of California Berkeley
           2006-2013, The University of Colorado Denver
License: BSD-3-Clause

Files: numpy/random/src/mt19937/*
Copyright: 2003-2005, Jean-Sebastien Roy <js@jeannot.org>
           1997-2002, Makoto Matsumoto and Takuji Nishimura
License: BSD-3-clause or Expat

Files: numpy/random/src/pcg64/*
       numpy/random/src/sfc64/*
Copyright: 2014-2018, Melissa O'Neill <oneill@pcg-random.org>
License: Expat

Files: numpy/random/src/splitmix64/*
Copyright: 2015, Sebastiano Vigna <vigna@acm.org>
License: CC0

Files: vendored-meson/meson/*
Copyright: 2012-2023, The Meson development team
License: Apache-2

Files: vendored-meson/meson/mesonbuild/compilers/c_function_attributes.py
       vendored-meson/meson/test?cases/frameworks/6?gettext/data3/*
Copyright: 2013, Gabriele Svelto <gabriele.svelto@gmail.com>
           2015-2021, Matthias Klumpp <matthias@tenstral.net>
           2019, Takao Fujiwara <takao.fujiwara1@gmail.com>
License: FSFAP

Files: .spin/*
Copyright: 2021-2022, Scientific Python project
License: BSD-3-Clause

License: Apache-2
 Licensed under the Apache License, Version 2.0 (the "License");
 you may not use this file except in compliance with the License.
 You may obtain a copy of the License at
 .
     http://www.apache.org/licenses/LICENSE-2.0
 .
 Unless required by applicable law or agreed to in writing, software
 distributed under the License is distributed on an "AS IS" BASIS,
 WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 See the License for the specific language governing permissions and
 limitations under the License.
 .
 On Debian systems, you can find the full license text in
 "/usr/share/common-licenses/Apache-2.0".

License: BSD-3-Clause
 Redistribution and use in source and binary forms, with or without
 modification, are permitted provided that the following conditions are met:
 .
 1. Redistributions of source code must retain the above copyright notice,
    this list of conditions and the following disclaimer.
 .
 2. Redistributions in binary form must reproduce the above copyright notice,
    this list of conditions and the following disclaimer in the documentation
    and/or other materials provided with the distribution.
 .
 3. Neither the name of the copyright holder nor the names of its contributors
    may be used to endorse or promote products derived from this software
    without specific prior written permission.
 .
 THIS 
```

</details>

### OpenCV (Debian python3-opencv) 4.10.0+dfsg-5

- Project: https://opencv.org
- Declared license: Apache-2.0

<details>
<summary><code>copyright</code></summary>

```text
Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: OpenCV
Source: https://opencv.org
Files-Excluded:
 3rdparty
 doc/js_tutorials/js_assets/lena.jpg
 doc/js_tutorials/js_assets/lenaFace.png
 doc/tutorials/dnn/images/lena_hed.jpg
 modules/core/misc/objc/test/resources/lena.png
 modules/highgui/src/files_Qt/Milky
 modules/java/test/common_test/res/drawable/lena.png
 modules/objdetect/doc/pics/lena-face-detection.jpg
 samples/data/lena.jpg
 samples/data/lena_tmpl.jpg
 samples/java/clojure/simple-sample/resources
 samples/java/clojure/simple-sample/resources/images
 samples/java/clojure/simple-sample/resources/images/lena.png
 samples/winrt/OcvImageProcessing/OcvImageProcessing/Assets/Lena.png
 samples/winrt_universal/PhoneTutorial/Lena.png
 samples/wp8/OcvRotatingCube/PhoneXamlDirect3DApp1/PhoneXamlDirect3DApp1/Assets/Lena.png
 samples/wp8/OpenCVXaml/OpenCVXaml/Assets/Lena.png
Files-Excluded-contrib:
 modules/xfeatures2d

Files: *
Copyright: 2000-2022, Intel Corporation, all rights reserved.
           2009-2011, Willow Garage Inc., all rights reserved.
           2009-2016, NVIDIA Corporation, all rights reserved.
           2010-2013, Advanced Micro Devices, Inc., all rights reserved.
           2015-2022, OpenCV Foundation, all rights reserved.
           2008-2016, Itseez Inc., all rights reserved.
           2019-2022, Xperience AI, all rights reserved.
           2019-2022, Shenzhen Institute of Artificial Intelligence and Robotics for Society, all rights reserved.
           Respective opencv contributors.
License: Apache-2.0 AND BSD-3-Clause
Comment: upstream relicensed the whole project to Apache-2.0, but a large
 portion of the source tree remains to be licensed under BSD-3-Clause.

# /* apps */

Files: apps/annotation/opencv_annotation.cpp
       apps/createsamples/*.cpp
       apps/createsamples/*.hpp
       apps/traincascade/old_ml*.cpp
       apps/traincascade/old_ml*.hpp
       apps/visualisation/opencv_visualisation.cpp
Copyright: 2000-2008, Intel Corporation
           2009, Willow Garage Inc.
           2013, OpenCV Foundation
License: BSD-3-Clause

# /* cmake */

Files: cmake/FindCUDA/*
Copyright: 2008 - 2009 NVIDIA Corporation.
           2007-2009 Scientific Computing and Imaging Institute, University of Utah
License: Expat

Files: cmake/OpenCVFindAtlas.cmake
       cmake/OpenCVFindOpenBLAS.cmake
Copyright: 2014, 2015, The Regents of the University of California
           2014, 2015, the respective contributors
License: BSD-2-Clause
Comment: upstream copied these files from src:caffe

# /* contrib */

Files: contrib/modules/ximgproc/src/scansegment.cpp
Copyright: 2021, Dr Seng Cheong Loke (lokesengcheong@gmail.com)
License: Apache-2.0

# /* data */

Files: data/*
Copyright: 2000, Intel Corporation, all rights reserved.
           2014-2016, Joseph Howse (Nummist Media Corporation Limited)
           2004, Hannes Kruppa and Bernt Schiele (ETH Zurich)
           2011, Modesto Castrillon-Santana (IUSIANI, Universidad de Las Palmas de Gran Canaria, Spain)
           2017, Puttemans Steven, Can Ergun and Toon Goedeme
License: BSD-3-Clause

# /* doc */

Files: doc/pattern_tools/svgfig.py
Copyright: 2008 Jim Pivarski <jpivarski@gmail.com>
License: GPL-2.0+

# /* include */

Files: include/opencv2/opencv.hpp
Copyright: 2000-2008, Intel Corporation, all rights reserved.
           2009-2010, Willow Garage Inc., all rights reserved.
License: BSD-3-Clause

# /* platforms */ 

Files: platforms/winrt/*
Copyright: Microsoft Open Technologies, Inc.
License: BSD-3-Clause

# /* samples */

Files: samples/cpp/stereo_calib.cpp
Copyright: Gary Bradski and Adrian Kaehler
License: STEREO_CALIB_PERMISSIVE
 Right to use this code in any way you want without warranty, support or
 any guarantee of it working.

Files: samples/cpp/logistic_regression.cpp
       samples/cpp/tutorial_code/gapi/face_beautification/face_beautification.cpp
       samples/winrt/FaceDetection/FaceDetection/Assets/haarcascade_frontalface_alt.xml
Copyright: Copyright (C) 2000-2008, Intel Corporation, all rights reserved.
 Copyright (C) 2008-2011, Willow Garage Inc., all rights reserved.
License: BSD-3-Clause

Files: samples/cpp/stereo_match.cpp
Copyright: 2010 Argus Corp
License: Apache-2.0

Files: samples/cpp/videocapture_gphoto2_autofocus.cpp
Copyright: 2015, Piotr Dobrowolski dobrypd[at]gmail[dot]com
License: BSD-2-Clause

Files: samples/va_intel/va_intel_interop.cpp
Copyright: 2007-2008 Intel Corporation
License: Expat

Files: samples/winrt/JavaScript/*
       samples/winrt/ImageManipulations/*
       samples/winrt_universal/VideoCaptureXAML/*
Copyright: Microsoft Corporation.
           Microsoft Open Technologies, Inc.
License: Apache-2.0

# /* modules */

Files: modules/calib3d/misc/objc/test/Calib3dTest.swift
Copyright: Giles Payne
License: Apache-2.0

Files: modules/core/3rdparty/SoftFloat/*
Copyright: 2017 John R. Hauser
License: BSD-3-Clause

Files: modules/dnn/src/onnx/opencv-onnx.proto
Copyright: 2018 Facebook Inc. and Microsoft Corporation
License: Expat

Files: modules/dnn/src/caffe/opencv-caffe.proto
Copyright: 2014, The Regents of the University of California
           2014, Caffe Contributors
License: BSD-2-Clause

Files: modules/dnn/src/opencl/lrn.cl
       modules/dnn/src/opencl/pooling.cl
       modules/dnn/src/opencl/softmax.cl
Copyright: 2015, Advanced Micro Devices, Inc.
License: BSD-2-Clause

Files: modules/dnn/src/torch/*
Copyright:2011-2014 Idiap Research Institute (Ronan Collobert)
          2012-2014 Deepmind Technologies (Koray Kavukcuoglu)
          2011-2012 NEC Laboratories America (Koray Kavukcuoglu)
          2011-2013 NYU (Clement Farabet)
          2006-2010 NEC Laboratories America (Ronan Collobert, Leon Bottou, Iain Melvin, Jason Weston)
          2006      Idiap Research Institute (Samy Bengio)
          2001-2004 Idiap Research Institute (Ronan Collobert, Samy Bengio, Johnny Mariethoz)
          2013,     OpenCV Foundation
License: BSD-3-Claus
```

</details>

### requests 2.32.3

- Project: https://requests.readthedocs.io
- Declared license: Apache-2.0

<details>
<summary><code>LICENSE</code></summary>

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.
```

</details>

### urllib3 2.3.0

- Declared license: MIT

<details>
<summary><code>LICENSE.txt</code></summary>

```text
MIT License

Copyright (c) 2008-2020 Andrey Petrov and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>
