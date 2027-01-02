"""Check the rank interval, active lifts, chart and finite-field witnesses."""
from .lifts import (verify_lifts, verify_dense_chord, verify_scale_cover,
                    verify_block_pencil, verify_symmetric_pencil)

if __name__ == "__main__":
    verify_symmetric_pencil.main()
    verify_block_pencil.main()
    verify_lifts.main()
    verify_dense_chord.main()
    verify_scale_cover.main()
