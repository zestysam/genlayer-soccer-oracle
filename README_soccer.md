# SoccerScoreOracle — GenLayer Intelligent Contract

A decentralized soccer score oracle built on GenLayer Bradbury Testnet.
Fetches live MLS match scores from ESPN's free API using GenLayer's
non-deterministic execution and stores them on-chain through validator consensus.

## What Makes This Special

Traditional smart contracts cannot access real-world data. This oracle uses
gl.get_webpage to fetch live MLS scores from ESPN and gl.eq_principle_strict_eq
to ensure all validators agree on the result before storing on-chain.

## Contract Details

- Network: GenLayer Bradbury Testnet
- Contract Address: 0xb18980D1Ee8F91127ED86BF20aDDA22A436fef4a
- Language: Python (GenVM)
- Data Source: ESPN API (no key required)
- League: MLS (Major League Soccer)

## Methods

### Read (free)
- get_latest_match() — returns match name
- get_score() — returns score in Home X - Y Away format
- get_status() — returns match status (live, final, scheduled)
- get_all() — returns full match info in one call

### Write
- update_scores() — fetches latest MLS scores from ESPN via AI consensus

## How It Works

1. Anyone calls update_scores()
2. GenLayer validators independently fetch ESPN's MLS scoreboard API
3. eq_principle_strict_eq ensures all validators return identical data
4. Consensus is reached and scores are stored on-chain
5. Anyone can read the scores for free via view methods

## Built By

- Builder: Zestysam
- Platform: GenLayer Studio + Pydroid 3 (Android)
- Testnet: Bradbury
