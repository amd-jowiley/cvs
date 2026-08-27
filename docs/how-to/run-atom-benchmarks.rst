.. meta::
  :description: Run ATOM inference benchmarks with CVS, single-node and multinode
  :keywords: CVS, ATOM, inference, benchmark, multinode, LLM, ROCm

******************************
Run ATOM inference benchmarks
******************************

The ATOM suite measures LLM serving throughput, latency, and accuracy on AMD Instinct GPUs. One parametrized suite covers single-node and multinode pipeline-parallel runs — you select the topology and execution driver in the configuration file, not by choosing a different suite name.

This page walks through a first run. For the full schema, every metric tier, and the threshold grammar, see :doc:`/reference/configuration-files/atom`.

Prerequisites
=============

On every cluster node:

- **Docker** installed, with the SSH user able to run it (passwordless ``sudo docker`` or membership in the ``docker`` group).
- **Host driver** loaded, so ``/dev/kfd``, ``/dev/dri/*``, and ``/dev/infiniband/*`` are present for passthrough.
- **An ATOM image** either already loaded or pullable from a reachable registry. Single-node variants with ``params.driver: atom`` invoke ``atom.entrypoints.openai_server`` and ``atom.benchmarks.benchmark_serving`` inside the container. Multinode pipeline-parallel variants use ``params.driver: vllm_atom`` or ``sglang`` as the coordinator.
- **Model weights** staged on a shared filesystem that every node mounts at the same path (typically ``paths.models_dir``, default ``/home/models``). Weights must be present before the run when ``model.remote`` is ``0``.
- **A Hugging Face token file** at ``paths.hf_token_file``, if the model needs authenticated download.

On the head node where you launch ``cvs run``:

- CVS installed (see :doc:`/install/cvs-install`).
- SSH key-based access to every cluster node.

For a multinode run, additionally have on hand:

- The **head node address** for ``params.master_addr``.
- The **network interface name** used for inter-node traffic, for example ``ens51f1np1``. Set ``roles.server.ib_netdev`` when ``params.nnodes > 1`` and the driver is ``vllm_atom`` or ``sglang``. Find it with ``ip -br addr`` on a node.

Step 1: Copy configuration and cluster files
=============================================

List shipped ATOM variants:

.. code:: bash

  cvs copy-config inference/atom

Copy the variant that matches your topology. Place each config and its sibling threshold file in a **dedicated subdirectory** so threshold discovery is unambiguous:

.. code:: bash

  mkdir -p ~/input/config_file/inference/atom/single
  cvs copy-config inference/atom/mi300x_atom_deepseek-r1_fp8_single.json \
    --output ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_single.json
  cvs copy-config inference/atom/mi300x_atom_deepseek-r1_fp8_single_threshold.json \
    --output ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_single_threshold.json

For a **two-node pipeline-parallel** run:

.. code:: bash

  mkdir -p ~/input/config_file/inference/atom/distributed
  cvs copy-config inference/atom/mi300x_atom_deepseek-r1_fp8_distributed.json \
    --output ~/input/config_file/inference/atom/distributed/mi300x_atom_deepseek-r1_fp8_distributed.json
  cvs copy-config inference/atom/mi300x_atom_deepseek-r1_fp8_distributed_threshold.json \
    --output ~/input/config_file/inference/atom/distributed/mi300x_atom_deepseek-r1_fp8_distributed_threshold.json

Copy the ATOM cluster file template:

.. code:: bash

  mkdir -p ~/input/cluster_file
  cvs copy-config atom_cluster.json --output ~/input/cluster_file/atom_cluster.json

Step 2: Fill in the placeholders
================================

Every value marked ``<changeme>`` must be replaced before the run.

In the **cluster file**, set your SSH user, private key path, and node addresses. The number of hosts in ``node_dict`` must match ``params.nnodes`` in the config (one host for single-node; two for multinode PP). See :doc:`/how-to/run-with-containers` for a walkthrough.

In the **configuration file**, set at minimum:

- ``container.image`` — your ATOM (or vLLM-ATOM / SGLang) image tag.
- ``container.name`` — must match the cluster file container name (``atom_mi300x`` or ``atom_mi355x``).
- ``paths.shared_fs`` — shared filesystem root on GPU nodes.
- ``paths.models_dir`` — where model weights live; must be bind-mounted into the container.
- ``paths.hf_token_file`` — path to your Hugging Face token file on the launcher.
- ``model.id`` — the HuggingFace model id to serve.
- ``roles.server.atom_args`` — inline ATOM server CLI tokens (required when ``params.driver`` is ``atom``).

For a **multinode** configuration with ``params.driver: vllm_atom`` or ``sglang``, also set:

- ``params.master_addr`` — head node address reachable from every worker.
- ``roles.server.ib_netdev`` — the interface name for NCCL socket traffic.

.. tip::

  Leave ``enforce_thresholds`` set to ``false`` for your first run on new hardware. The suite then measures and records everything without failing on thresholds you have not calibrated yet. Set it to ``true`` once lab numbers are captured in the sibling ``*_threshold.json``.

Step 3: Run the suite
=====================

Single-node W1 run (``params.driver: atom``):

.. code:: bash

  cvs run atom \
    --cluster_file ~/input/cluster_file/atom_cluster.json \
    --config_file ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_single.json \
    --html ~/cvs_results/atom-w1-single.html --self-contained-html \
    --log-file ~/cvs_results/atom-w1-single.log -vvv

Multinode PP run (``params.driver: vllm_atom``):

.. code:: bash

  cvs run atom \
    --cluster_file ~/input/cluster_file/atom_cluster.json \
    --config_file ~/input/config_file/inference/atom/distributed/mi300x_atom_deepseek-r1_fp8_distributed.json \
    --html ~/cvs_results/atom-w1-distributed.html --self-contained-html \
    --log-file ~/cvs_results/atom-w1-distributed.log -vvv

The suite name is always ``atom``. There is no separate distributed suite — a multinode run is the same command with a multinode configuration file and a two-host cluster file.

For a **one-cell smoke**, filter with ``-k``:

.. code:: bash

  cvs run atom \
    --cluster_file ~/input/cluster_file/atom_cluster.json \
    --config_file ~/input/config_file/inference/atom/single/mi300x_atom_deepseek-r1_fp8_single.json \
    -k "w1_1k_1k-conc128" --html ~/cvs_results/atom-smoke.html --self-contained-html

.. note::

  ``--self-contained-html`` only takes effect together with ``--html``. Always pass both so the report is a single file you can copy off the cluster.

  Any flag CVS does not recognize is passed straight through to pytest, so options such as ``-vvv`` and ``--capture=tee-sys`` work as usual.

Step 4: Read the results
========================

Open the HTML report. Each lifecycle stage, sweep cell, and metric tier is its own row:

- **Lifecycle rows** — container launch, topology discovery, model fetch, OpenAI-compatible smoke, server health, then teardown. These tell you *how far* the run got.
- **Inference rows** — one per sweep cell, labelled like ``w1_1k_1k-conc128``.
- **Metric tier rows** — one per tier per cell (throughput, TTFT, TPOT, health, scaling, record). A tier that does not apply (for example scaling on single-node) is skipped rather than failed.
- **Results table** — the summary near the end, also printed to the console.

When ``--html`` is set, the report bundle may include an **ATOM Run Deck** (``atom_run_deck.html`` and related artifacts) for interactive charts.

Per-cell logs land under the configured ``paths.log_dir`` on cluster nodes. When a run fails, read the **server log** on the GPU node, not just the CVS client log — GPU exceptions, weight-loading failures, and OOM kills often appear only there.

Execution drivers
=================

``params.driver`` selects how the server and benchmark client are launched:

.. list-table::
   :widths: 2 6
   :header-rows: 1

   * - Driver
     - Use when
   * - ``atom``
     - Single-node (and SPMD data-parallel multinode). Native ``openai_server`` + ``benchmark_serving``.
   * - ``vllm_atom``
     - Multinode **pipeline parallel** (``PP=2``). vLLM coordinator with ATOM ROCm kernels.
   * - ``sglang``
     - Multinode PP via SGLang coordinator (cross-engine parity stems).
   * - ``vllm``
     - Legacy uplift path (GPT-OSS only).

W1 single-node reference configs use ``driver: atom``. Shipped multinode PP stems use ``driver: vllm_atom``.

Threshold files and metric tiers
================================

Each variant has a sibling ``*_threshold.json``. Cell keys look like:

- Single-node: ``ISL=1024,OSL=1024,TP=8,CONC=128``
- Multinode PP: ``ISL=1024,OSL=1024,TP=8,PP=2,NNODES=2,CONC=128``

When ``enforce_thresholds: true``, every gated metric in :data:`cvs.lib.inference.atom.atom_parsing.GATED_METRICS` needs a spec for each cell you run. Metric tiers group related ``client.*`` keys (throughput, ttft, tpot, health).

Common pitfalls
===============

**Ambiguous threshold discovery.** If the config file's parent directory contains more than one ``*threshold.json``, loading fails. Use one subdirectory per variant pair, or set ``threshold_json`` explicitly in the config.

**Host count mismatch.** ``len(node_dict)`` in the cluster file must equal ``params.nnodes``. A single-host cluster file with a distributed config (or the reverse) fails validation.

**``ib_netdev`` missing on multinode PP.** When ``params.nnodes > 1`` and the driver is ``vllm_atom`` or ``sglang``, set ``roles.server.ib_netdev`` to a real interface name. There is no ``auto`` value.

**Container image overwritten with empty string.** If the variant ``container`` block omits ``image``, it can overwrite the cluster file's image. Set ``container.image`` in whichever file defines the block.

**The sweep is slower than expected.** When ``params.reuse_server_across_sweep`` is ``true``, cells that differ only in concurrency reuse the warm server. Changing ISL, OSL, TP, PP, or server arguments forces a restart and weight reload.

**Every metric tier row skips.** The benchmark produced no parseable results, or a prior lifecycle stage failed. Check ``client.log`` and the server log for the cell.

See also
========

- :doc:`/reference/configuration-files/atom` — full configuration schema, parameters, and pytest layout
- :doc:`/reference/configuration-files/cluster-file` — cluster file schema
- :doc:`/how-to/run-with-containers` — container backend in depth
- :doc:`/how-to/run-cvs-tests` — running other CVS suites
