const { ethers } = require("hardhat");

async function main() {
  const [deployer] = await ethers.getSigners();
  
  console.log("🚀 Deploying AttackRegistry contract...");
  console.log("📝 Deployer address:", deployer.address);
  console.log("💰 Account balance:", (await deployer.getBalance()).toString());

  // Deploy AttackRegistry contract
  const AttackRegistry = await ethers.getContractFactory("AttackRegistry");
  console.log("⏳ Deploying contract...");
  
  const attackRegistry = await AttackRegistry.deploy();
  await attackRegistry.deployed();

  console.log("✅ AttackRegistry deployed to:", attackRegistry.address);
  console.log("🔗 Transaction hash:", attackRegistry.deployTransaction.hash);
  
  // Verify deployment
  console.log("🔍 Verifying deployment...");
  const attackCount = await attackRegistry.getAttackCount();
  console.log("📊 Initial attack count:", attackCount.toString());
  
  console.log("\n📋 Deployment Summary:");
  console.log("Contract Address:", attackRegistry.address);
  console.log("Network:", (await ethers.provider.getNetwork()).name);
  console.log("Chain ID:", (await ethers.provider.getNetwork()).chainId);
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error("❌ Deployment failed:", error);
    process.exit(1);
  });
