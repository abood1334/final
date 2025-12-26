// contracts/ignition/modules/AttackRegistry.ts
import { buildModule } from "@nomicfoundation/hardhat-ignition/modules";

export default buildModule("AttackRegistryModule", (m) => {
  const attackRegistry = m.contract("AttackRegistry");

  return { attackRegistry };
});